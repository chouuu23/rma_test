from odoo import models, fields, api


class HospitalAppointmentLine(models.Model):
    _name = "hos.appointment.line"
    _description = "Appointment Line"

    appointment_id = fields.Many2one(
        "hos.appointment",
        ondelete="cascade",
    )

    product_id = fields.Many2one(
        "product.product",
        required=True,
    )

    price_unit = fields.Float(
        string="Price",
    )

    subtotal = fields.Float(
        compute="_compute_subtotal",
        store=True,
    )

    @api.depends("price_unit")
    def _compute_subtotal(self):
        for rec in self:
            rec.subtotal = rec.price_unit

    @api.onchange("product_id")
    def _onchange_product(self):
        if self.product_id:
            rec = self
            rec.price_unit = rec.product_id.lst_price