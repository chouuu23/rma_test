from passlib.crypto import des

from odoo import models, fields


class SchoolSubject(models.Model):
    _name = "school.subject"
    _description = "School Subject"

    name = fields.Char(string="Name")