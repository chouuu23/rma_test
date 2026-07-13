from odoo import models, fields, api

class HospitalDisease(models.Model):
    _name = "hospital.disease"
    _description = "Hospital Disease"

    name = fields.Char(
        string="Disease Name",
        required=True
    )

    description = fields.Text(
        string="Description"
    )

    patient_ids = fields.Many2many(
        "hospital.patient",
        "patient_disease_rel",
        "disease_id",
        "patient_id",
        string="Patients",
    )

    patient_count = fields.Integer(
        string="Patients",
        compute="_compute_patient_count"
    )

    @api.depends("patient_ids")
    def _compute_patient_count(self):
        for rec in self:
            rec.patient_count = len(rec.patient_ids)