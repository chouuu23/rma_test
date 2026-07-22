from odoo import api, fields, models


class SchoolVendorBillLine(models.Model):
    _name = "school.vendor.bill.line"
    _description = "Vendor Bill Line"

    bill_id = fields.Many2one(
        "school.vendor.bill",
        required=True,
        ondelete="cascade",
    )

    book_id = fields.Many2one(
        "school.book",
        required=True,
    )

    quantity = fields.Integer()

    unit_price = fields.Float()

    subtotal = fields.Float(
        compute="_compute_subtotal",
        store=True,
    )

    @api.depends("quantity", "unit_price")
    def _compute_subtotal(self):
        for line in self:
            line.subtotal = line.quantity * line.unit_price