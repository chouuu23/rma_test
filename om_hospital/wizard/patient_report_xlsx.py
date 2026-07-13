from odoo import models
from odoo.http import request
import io
import xlsxwriter
import base64


class PatientReportXlsx(models.TransientModel):
    _name = "patient.report.xlsx"
    _description = "Export Patient Report"

    def action_export_xlsx(self):

        output = io.BytesIO()

        workbook = xlsxwriter.Workbook(output)
        worksheet = workbook.add_worksheet("Patients")

        # Header
        worksheet.write(0, 0, "Patient")
        worksheet.write(0, 1, "Age")
        worksheet.write(0, 2, "Gender")
        worksheet.write(0, 3, "Doctor")

        patients = self.env["hospital.patient.report"].search([])

        row = 1

        for patient in patients:
            worksheet.write(row, 0, patient.patient_name or "")
            worksheet.write(row, 1, patient.age or 0)
            worksheet.write(row, 2, patient.gender or "")
            worksheet.write(row, 3, patient.doctor_name or "")
            row += 1

        workbook.close()

        output.seek(0)

        data = base64.b64encode(output.read())

        attachment = self.env["ir.attachment"].create({
            "name": "Patient_Report.xlsx",
            "type": "binary",
            "datas": data,
            "mimetype":
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        })

        return {
            "type": "ir.actions.act_url",
            "url": "/web/content/%s?download=true" % attachment.id,
            "target": "self",
        }