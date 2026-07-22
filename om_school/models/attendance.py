from odoo import models, fields


class SchoolAttendance(models.Model):
    _name = "school.attendance"
    _description = "Student Attendance"
    _rec_name = "student_id"
    _order = "date desc, student_id"

    student_id = fields.Many2one(
        "school.student",
        string="Student",
        required=True
    )

    teacher_id = fields.Many2one(
        "school.teacher",
        string="Teacher"
    )

    subject_id = fields.Many2one(
        "school.subject",
        string="Subject"
    )

    date = fields.Date(
        string="Date",
        default=fields.Date.today
    )

    status = fields.Selection([
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('late', 'Late'),
        ('leave', 'Leave')
    ], default='present')

    remark = fields.Text(string="Remark")

    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
    ], string="State", default='draft', tracking=True)

    def action_submit(self):
        self.write({'state': 'submitted'})

    def action_approve(self):
        self.write({'state': 'approved'})

    def action_reset(self):
        self.write({'state': 'draft'})