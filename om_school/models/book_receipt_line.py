from odoo import models, fields, api


class SchoolBookReceiptLine(models.Model):
    _name = "school.book.receipt.line"
    _description = "Book Receipt Line"

    receipt_id = fields.Many2one(
        "school.book.receipt",
        string="Receipt",
        required=True,
        ondelete="cascade",
    )

    book_id = fields.Many2one(
        "school.book",
        string="Book",
        required=True,
    )

    quantity = fields.Integer(
        string="Received Quantity",
        default=1,
        required=True,
    )

    unit_price = fields.Float(
        string="Unit Price"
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