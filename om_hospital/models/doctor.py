from odoo import models, fields

class HospitalDoctor(models.Model):
    _name = "hospital.doctor"
    _description = "Hospital Doctor"

    name = fields.Char(string="Doctor Name", required=True)

    image_1920 = fields.Image(string="Photo")

    specialization = fields.Char(string="Specialization")

    phone = fields.Char(string="Phone")

    email = fields.Char(string="Email")

    experience = fields.Integer(string="Years of Experience")

    state = fields.Selection([
        ('available', 'Available'),
        ('busy', 'Busy'),
        ('leave', 'On Leave'),
    ], string="State", default="available")

    patient_ids = fields.One2many(
        "hospital.patient",
        "doctor_id",
        string="Patients"
    )