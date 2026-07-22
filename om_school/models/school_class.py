from odoo import models, fields, api




class SchoolClass(models.Model):
    _name = "school.class"
    _description = "School Class"

    name = fields.Char(
        string="Class Name",
        required=True
    )

    bachelor = fields.Selection([
        ('1', 'year 1'),
        ('2', 'year 2'),
        ('3', 'year 3'),
        ('4', 'year 4'),
        ('5', 'year 5'),
    ], string="Bachelor", required=True)

    room = fields.Char(
        string="Room"
    )

    capacity = fields.Integer(
        string="Capacity"
    )

    teacher_id = fields.Many2one(
        "school.teacher",
        string="Class Teacher",
        required=True
    )

    # 👇 Add this
    student_ids = fields.One2many(
        "school.student",
        "class_id",
        string="Students"
    )

    student_count = fields.Integer(
        string="Students",
        compute="_compute_student_count",
        store=True,
    )

    available_seats = fields.Integer(
        string="Available Seats",
        compute="_compute_available_seats",
        store=True,
    )

    @api.depends("student_ids")
    def _compute_student_count(self):
        for record in self:
            record.student_count = len(record.student_ids)

    @api.depends("capacity", "student_ids")
    def _compute_available_seats(self):
        for record in self:
            record.available_seats = record.capacity - len(record.student_ids)