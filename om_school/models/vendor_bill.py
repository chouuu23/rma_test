from odoo import api, fields, models


class SchoolVendorBill(models.Model):
    _name = "school.vendor.bill"
    _description = "Vendor Bill"

    name = fields.Char(
        string="Bill Number",
        default="New",
        readonly=True,
        copy=False,
    )

    supplier_id = fields.Many2one(
        "school.supplier",
        string="Supplier",
        required=True,
    )

    purchase_order_id = fields.Many2one(
        "school.purchase.order",
        string="Purchase Order",
    )

    receipt_id = fields.Many2one(
        "school.book.receipt",
        string="Book Receipt",
    )

    bill_date = fields.Date(
        default=fields.Date.today,
    )

    state = fields.Selection([
        ("draft", "Draft"),
        ("posted", "Posted"),
        ("paid", "Paid"),
        ("cancel", "Cancelled"),
    ], default="draft", tracking=True)

    line_ids = fields.One2many(
        "school.vendor.bill.line",
        "bill_id",
        string="Bill Lines",
    )

    total_amount = fields.Float(
        compute="_compute_total",
        store=True,
    )

    @api.depends("line_ids.subtotal")
    def _compute_total(self):
        for bill in self:
            bill.total_amount = sum(
                bill.line_ids.mapped("subtotal")
            )

    def action_post(self):
        for bill in self:
            bill.state = "posted"

    def action_register_payment(self):
        for bill in self:
            bill.state = "paid"

    def action_cancel(self):
        for bill in self:
            bill.state = "cancel"

    def action_reset_draft(self):
        for bill in self:
            bill.state = "draft"