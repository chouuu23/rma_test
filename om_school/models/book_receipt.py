from odoo import models, fields, api
from odoo.exceptions import UserError


class SchoolBookReceipt(models.Model):
    _name = "school.book.receipt"
    _description = "Book Receipt"

    name = fields.Char(
        string="Receipt Number",
        default="New",
        readonly=True,
        copy=False,
    )

    purchase_order_id = fields.Many2one(
        "school.purchase.order",
        string="Purchase Order",
        required=True,
    )

    supplier_id = fields.Many2one(
        "school.supplier",
        string="Supplier",
        required=True,
    )

    receipt_date = fields.Date(
        string="Receipt Date",
        default=fields.Date.today,
    )

    state = fields.Selection([
        ("draft", "Draft"),
        ("done", "Received"),
    ], default="draft")

    line_ids = fields.One2many(
        "school.book.receipt.line",
        "receipt_id",
        string="Received Books",
    )

    vendor_bill_ids = fields.One2many(
        "school.vendor.bill",
        "receipt_id",
        string="Vendor Bills",
    )

    def action_validate(self):
        for receipt in self:
            receipt.state = "done"


    def action_create_vendor_bill(self):
        self.ensure_one()

        # Prevent duplicate bills
        existing_bill = self.env["school.vendor.bill"].search([
            ("receipt_id", "=", self.id)
        ], limit=1)

        if existing_bill:
            raise UserError("A Vendor Bill already exists for this receipt.")

        # Create bill
        bill = self.env["school.vendor.bill"].create({
            "supplier_id": self.supplier_id.id,
            "purchase_order_id": self.purchase_order_id.id,
            "receipt_id": self.id,
        })

        # Copy receipt lines
        for line in self.line_ids:
            self.env["school.vendor.bill.line"].create({
                "bill_id": bill.id,
                "book_id": line.book_id.id,
                "quantity": line.quantity,
                "unit_price": line.unit_price,
            })

        # Open the created bill
        return {
            "type": "ir.actions.act_window",
            "res_model": "school.vendor.bill",
            "res_id": bill.id,
            "view_mode": "form",
            "target": "current",
        }

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("name", "New") == "New":
                vals["name"] = self.env["ir.sequence"].next_by_code(
                    "school.book.receipt"
                ) or "New"

        return super().create(vals_list)

    amount_total = fields.Float(
        string="Grand Total",
        compute="_compute_amount_total",
        store=True,
    )

    @api.depends("line_ids.subtotal")
    def _compute_amount_total(self):
        for receipt in self:
            receipt.amount_total = sum(receipt.line_ids.mapped("subtotal"))