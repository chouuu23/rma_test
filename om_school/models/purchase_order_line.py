from odoo import models, fields, api


class SchoolPurchaseOrderLine(models.Model):
    _name = "school.purchase.order.line"
    _description = "School Purchase Order Line"

    order_id = fields.Many2one(
        "school.purchase.order",
        string="Purchase Order",
        required=True,
        ondelete="cascade",
    )

    book_id = fields.Many2one(
        "school.book",
        string="Book",
        required=True,
    )

    quantity = fields.Integer(
        string="Quantity",
        default=1,
        required=True,
    )

    unit_price = fields.Float(
        string="Unit Price",
        required=True,
    )

    subtotal = fields.Float(
        string="Subtotal",
        compute="_compute_subtotal",
        store=True,
    )

    @api.depends("quantity", "unit_price")
    def _compute_subtotal(self):
        for line in self:
            line.subtotal = line.quantity * line.unit_price

    @api.onchange("book_id")
    def _onchange_book_id(self):
        if self.book_id:
            self.unit_price = self.book_id.purchase_price