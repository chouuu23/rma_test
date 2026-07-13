from odoo import models, fields


class SchoolStudent(models.Model):
    _name = "school.student"
    _description = "School Student"

    name = fields.Char(string="Name", required=True)

    age = fields.Integer(string="Age")

    gender = fields.Selection([
        ("male", "Male"),
        ("female", "Female"),
    ], string="Gender")

    class_id = fields.Many2one(
        "school.class",
        string="Class",
        required=True
    )