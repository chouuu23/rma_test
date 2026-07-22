from odoo import models, fields
print("========== PARTNER MODEL LOADED ==========")


class ResPartner(models.Model):
    _inherit = "res.partner"

    student_code = fields.Char(
        string="Student Code"
    )

    guardian_name = fields.Char(
        string="Guardian Name"
    )

    student_status = fields.Selection(
        [
            ("active", "Active"),
            ("inactive", "Inactive"),
        ],
        string="Student Status",
        default="active",
    )