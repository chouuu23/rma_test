from odoo import models, fields, api
from odoo.exceptions import UserError


class HospitalAppointment(models.Model):
    _name = "hos.appointment"
    _description = "Hospital Appointment"

    name = fields.Char(default="New")

    patient_id = fields.Many2one("hospital.patient", required=True)
    doctor_id = fields.Many2one("hospital.doctor")
    appointment_date = fields.Datetime(default=fields.Datetime.now)

    line_ids = fields.One2many(
        "hos.appointment.line",
        "appointment_id",
        string="Services",
    )

    management_fee = fields.Float(default=15.0)

    amount_total = fields.Float(
        compute="_compute_total",
        store=True,
    )

    note = fields.Text()

    sale_order_id = fields.Many2one(
        "sale.order",
        string="Quotation",
        readonly=True,
    )

    state = fields.Selection([
        ("draft", "Draft"),
        ("confirm", "Confirmed"),
        ("quotation", "Quotation"),
        ("done", "Done"),
        ("cancel", "Cancelled"),
    ], default="draft")

    @api.depends("line_ids.subtotal", "management_fee")
    def _compute_total(self):
        for rec in self:
            rec.amount_total = (
                sum(rec.line_ids.mapped("subtotal"))
                + rec.management_fee
            )

    def action_confirm(self):
        self.state = "confirm"

    def action_cancel(self):
        self.state = "cancel"

    def action_done(self):
        self.state = "done"

    def action_reset(self):
        self.state = "draft"

    def action_create_quotation(self):
        self.ensure_one()

        if self.sale_order_id:
            raise UserError("Quotation already exists.")

        if not self.line_ids:
            raise UserError("Please add at least one service.")

        partner = self.env["res.partner"].create({
            "name": self.patient_id.name,
            "email": self.patient_id.email,
        })

        sale_order = self.env["sale.order"].create({
            "partner_id": partner.id,
            "origin": self.name,
        })

        for line in self.line_ids:
            self.env["sale.order.line"].create({
                "order_id": sale_order.id,
                "product_id": line.product_id.id,
                "product_uom_qty": 1,
                "price_unit": line.price_unit,
                "name": line.product_id.display_name,
            })

        self.write({
            "sale_order_id": sale_order.id,
            "state": "quotation",
        })

        return {
            "type": "ir.actions.act_window",
            "res_model": "sale.order",
            "res_id": sale_order.id,
            "view_mode": "form",
            "target": "current",
        }