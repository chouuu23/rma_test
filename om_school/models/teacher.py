from odoo import models, fields


class SchoolTeacher(models.Model):
    _name = "school.teacher"
    _description = "School Teacher"

    name = fields.Char(string="Teacher Name", required=True)

    employee_id = fields.Char(string="Employee ID")

    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female')
    ], string="Gender")

    date_of_birth = fields.Date(string="Date of Birth")

    phone = fields.Char(string="Phone")

    email = fields.Char(string="Email")

    address = fields.Text(string="Address")

    specialization = fields.Many2one(
        "school.subject",
        string="Specialization",
    )

    salary = fields.Float(string="Salary")

    image = fields.Image(string="Photo")

    active = fields.Boolean(default=True)
