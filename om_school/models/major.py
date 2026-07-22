

from odoo import models, fields

class SchoolMajor(models.Model):
    _name = "school.major"
    _description = "School Major"
    _rec_name = "name"

    name=fields.Char(
        string="Major Name",
        required=True,
    )

    code=fields.Char(
        string="Major Code",
    )

    description = fields.Text(
        string="Description",
    )

    active = fields.Boolean(
        default = True
    )