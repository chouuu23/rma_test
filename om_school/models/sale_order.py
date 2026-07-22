from odoo import models,fields

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    student_id = fields.Many2one(
        "school.student",
        string='Student',
    )
#