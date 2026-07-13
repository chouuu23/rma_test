from odoo import models, fields, api
from odoo.exceptions import ValidationError
import logging


_logger =logging.getLogger(__name__)


class HospitalPatient(models.Model):
    _name = "hospital.patient"
    _description = "Hospital Patient"

    name = fields.Char(string="Name", required=True)
    age = fields.Integer(string="Age")
    email = fields.Char(string="Email")
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female')
    ], string="Gender")

    partner_id = fields.Many2one(
        "res.partner",
        string="Customer",
        readonly=True,
    )

    note = fields.Text(string="Note")



    # Many2one
    doctor_id = fields.Many2one(
        "hospital.doctor",
        string="Doctor"
    )

    # Many2many
    disease_ids = fields.Many2many(
        "hospital.disease",
        "patient_disease_rel",
        "patient_id",
        "disease_id",
        string="Diseases"
    )

    # Computed Field (Stored)
    status = fields.Char(
        string="Age Category",
        compute="_compute_status",
        store=True,
    )

    @api.depends("age")
    def _compute_status(self):
        for rec in self:
            if rec.age >= 18:
                rec.status = "Adult"
            else:
                rec.status = "Child"


    # @api.onchange("age")
    # def _onchange_age(self):
    #     if self.age >= 18:
    #         self.status ="adult"
    #     else:
    #         self.status = "child"


    @api.constrains("age")
    def _check_age(self):
        for rec in self:
            if rec.age < 0:
                raise ValidationError("Age cannot be negative!!!")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            vals["note"] = "Patient registered successfully!!!"

            partner = self.env["res.partner"].create({
                "name": vals.get("name"),
                "email": vals.get("email"),
            })

            vals["partner_id"] = partner.id

        return super().create(vals_list)

    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirm', 'Confirmed'),
        ('done', 'Done'),
        ('cancel', 'Cancelled'),
    ], string="Status", default="draft")

    def action_confirm(self):
        _logger.warning("==== CONFIRM BUTTON CLICK")
        self.state="confirm"

        template = self.env.ref(
            "om_hospital.email_template_patient_confirm"
        )
        _logger.warning(template)
        template.send_mail(self.id, force_send=True)

    def action_done(self):
        self.state ="done"

    def action_cancel(self):
        self.state = "cancel"

    def action_draft(self):
        self.state = "draft"

    def write(self, vals):
        _logger.warning("WRITE CALLED")
        _logger.warning(vals)
        return super().write(vals)
    def action_print_report(self):
        return self.env.ref(
            "om_hospital.action_patient_report"
        ).report_action(self)