from odoo import models, fields

class SchoolSchedule(models.Model):
    _name = "school.schedule"
    _description = "School Schedule"

    class_id = fields.Many2one("school.class", required=True)
    teacher_id = fields.Many2one("school.teacher", required=True)
    subject_id = fields.Many2one("school.subject", required=True)

    day = fields.Selection([
        ('monday', 'Monday'),
        ('tuesday', 'Tuesday'),
        ('wednesday', 'Wednesday'),
        ('thursday', 'Thursday'),
        ('friday', 'Friday'),
    ], required=True)

    start_time = fields.Float()
    end_time = fields.Float()