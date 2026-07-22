from odoo import models, fields, api


class SchoolPurchaseOrder(models.Model):
    _name = "school.purchase.order"
    _description = "School Purchase Order"
    _rec_name = "name"

    name = fields.Char(
        string="PO Number",
        required=True,
        copy=False,
        readonly=True,
        default="New",
    )

    supplier_id = fields.Many2one(
        "school.supplier",
        string="Supplier",
        required=True,
    )

    order_date = fields.Date(
        string="Order Date",
        default=fields.Date.today
    )

    expected_date = fields.Date(
        string="Expected Date"
    )

    state = fields.Selection([
        ("draft", "RFQ"),
        ("purchase", "Purchase Order"),
        ("done", "Done"),
        ("cancel", "Cancelled"),
    ], string="Status", default="draft", readonly=True)

    note = fields.Text(string="Notes")

    line_ids = fields.One2many(
        "school.purchase.order.line",
        "order_id",
        string="Books",
    )

    total_amount = fields.Float(
        string="Total Amount",
        compute="_compute_total_amount",
        store=True,
    )

    @api.depends("line_ids.subtotal")
    def _compute_total_amount(self):
        for order in self:
            order.total_amount = sum(order.line_ids.mapped("subtotal"))

    def action_confirm(self):
        """RFQ -> Purchase Order"""
        for order in self:
            order.state = "purchase"

    def action_receive(self):
        for order in self:

            # Create Receipt
            self.env["school.book.receipt"].create({
                "purchase_order_id": order.id,
                "supplier_id": order.supplier_id.id,
            })

            # Update Book Stock
            for line in order.line_ids:
                line.book_id.stock_quantity += line.quantity

            order.state = "done"


    def action_cancel(self):
        """Cancel the order"""
        for order in self:
            order.state = "cancel"

    def action_reset_draft(self):
        """Cancelled -> RFQ"""
        for order in self:
            order.state = "draft"

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("name", "New") == "New":
                vals["name"] = self.env["ir.sequence"].next_by_code(
                    "school.purchase.order"
                ) or "New"

        return super().create(vals_list)