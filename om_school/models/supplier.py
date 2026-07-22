from odoo import models, fields

class SchoolSupplier(models.Model):
    _name = "school.supplier"
    _description = "School Supplier"
    _rec_name ="name"

    name = fields.Char(string="Supplier Name", required=True)
    company=fields.Char(string="Company")
    contact_person=fields.Char(string="Contact Person")
    phone= fields.Char(string="Phone")
    email = fields.Char(string="Email")
    address = fields.Char(string="Address")
    active = fields.Boolean(default=True)
    notes = fields.Char(string="Notes")