from odoo import models, fields, tools


class HospitalPatientReport(models.Model):
    _name = "hospital.patient.report"
    _description = "Patient SQL Report"
    _auto = False
    _rec_name = "patient_name"

    patient_name = fields.Char(string="Patient")
    age = fields.Integer()
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
    ])

    doctor_name = fields.Char(string="Doctor")

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)

        self.env.cr.execute("""
            CREATE OR REPLACE VIEW hospital_patient_report AS (

                SELECT
                    hp.id,
                    hp.name AS patient_name,
                    hp.age,
                    hp.gender,
                    hd.name AS doctor_name

                FROM hospital_patient hp

                LEFT JOIN hospital_doctor hd
                    ON hp.doctor_id = hd.id

            )
        """)