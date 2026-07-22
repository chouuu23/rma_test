from odoo import models, fields, api


class SchoolDashboard(models.Model):
    _name = "school.dashboard"
    _description = "School Dashboard"

    name = fields.Char(default="Dashboard")

    total_students = fields.Integer(
        string="Students",
        compute="_compute_dashboard"
    )

    total_teachers = fields.Integer(
        string="Teachers",
        compute="_compute_dashboard"
    )

    total_subjects = fields.Integer(
        string="Subjects",
        compute="_compute_dashboard"
    )

    total_classes = fields.Integer(
        string="Classes",
        compute="_compute_dashboard"
    )

    total_fees = fields.Float(
        string="Total Fees",
        compute="_compute_dashboard"
    )

    male_students = fields.Integer(
        compute="_compute_dashboard"
    )

    female_students = fields.Integer(
        compute="_compute_dashboard"
    )

    unpaid_fees = fields.Integer(
        string="Unpaid Fees",
        compute="_compute_dashboard"
    )

    # Add here
    recent_student_ids = fields.Many2many(
        comodel_name="school.student",
        string="Recent Students",
        compute="_compute_dashboard"
    )

    today = fields.Date(
        string="Today",
        compute="_compute_dashboard"
    )

    current_user = fields.Char(
        string="Current User",
        compute="_compute_dashboard"
    )


    @api.depends()
    def _compute_dashboard(self):
        for rec in self:
            rec.total_students = self.env["school.student"].search_count([])

            rec.total_teachers = self.env["school.teacher"].search_count([])

            rec.total_subjects = self.env["school.subject"].search_count([])

            rec.total_classes = self.env["school.class"].search_count([])

            rec.total_fees = sum(
                self.env["school.fee"].search([]).mapped("amount")
            )

            rec.unpaid_fees = self.env["school.fee"].search_count([
                ("state", "!=", "completed")
            ])

            rec.male_students = self.env["school.student"].search_count([
                ("gender", "=", "male")
            ])

            rec.female_students = self.env["school.student"].search_count([
                ("gender", "=", "female")
            ])

            rec.today = fields.Date.today()
            rec.current_user = self.env.user.name

            rec.recent_student_ids = self.env["school.student"].search(
                [],
                order="create_date desc",
                limit=5
            )

    def action_view_students(self):
        return {
            "type": "ir.actions.act_window",
            "name": "Students",
            "res_model": "school.student",
            "view_mode": "list,form",
        }

    def action_view_teachers(self):
        return {
            "type": "ir.actions.act_window",
            "name": "Teachers",
            "res_model": "school.teacher",
            "view_mode": "list,form",
        }

    def action_view_subjects(self):
        return {
            "type": "ir.actions.act_window",
            "name": "Subjects",
            "res_model": "school.subject",
            "view_mode": "list,form",
        }

    def action_view_classes(self):
        return {
            "type": "ir.actions.act_window",
            "name": "Classes",
            "res_model": "school.class",
            "view_mode": "list,form",
        }

    def action_view_fees(self):
        return {
            "type": "ir.actions.act_window",
            "name": "School Fees",
            "res_model": "school.fee",
            "view_mode": "list,form",
        }

    def action_view_unpaid_fees(self):
        return {
            "type": "ir.actions.act_window",
            "name": "Unpaid Fees",
            "res_model": "school.fee",
            "view_mode": "list,form",
            "domain": [
                ("state", "!=", "completed")
            ],
        }

    def action_recent_students(self):
        students = self.env["school.student"].search(
            [],
            order="create_date desc",
            limit=5,
        )

        return {
            "type": "ir.actions.act_window",
            "name": "Recent Students",
            "res_model": "school.student",
            "view_mode": "list,form",
            "domain": [("id", "in", students.ids)],
        }