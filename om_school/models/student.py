from datetime import date
from odoo import models, fields, api



class SchoolStudent(models.Model):
    _name = "school.student"
    _description = "School Student"

    name = fields.Char(
        string="Name",
        required=True
    )

    partner_id = fields.Many2one(
        "res.partner",
        string="Customer",
        required=True,
    )

    date_of_birth = fields.Date(
        string="Date of Birth"
    )

    age = fields.Integer(
        string="Age",
        compute="_compute_age",
        store=True
    )

    gender = fields.Selection([
        ("male", "Male"),
        ("female", "Female"),
    ], string="Gender")

    class_id = fields.Many2one(
        "school.class",
        string="Class",
        required=True
    )

    major_id = fields.Many2one(
        "school.major",
        string="Major",
    )

    # Related fields from Customer
    phone = fields.Char(
        related="partner_id.phone",
        string="Phone",
        store=True,
        readonly=True,
    )

    email = fields.Char(
        related="partner_id.email",
        string="Email",
        store=True,
        readonly=True,
    )

    # # Student status
    # state = fields.Selection(
    #     [
    #         ("present", "Present"),
    #         ("absent", "Absent"),
    #     ],
    #     string="Status",
    #     default="present",
    # )

    @api.depends("date_of_birth")
    def _compute_age(self):
        today = date.today()

        for student in self:
            if student.date_of_birth:
                student.age = (
                        today.year
                        - student.date_of_birth.year
                        - (
                                (today.month, today.day)
                                < (
                                    student.date_of_birth.month,
                                    student.date_of_birth.day,
                                )
                        )
                )
            else:
                student.age = 0