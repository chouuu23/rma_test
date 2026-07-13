from odoo import models, fields

class ResPartner(models.Model):
    _inherit = "res.partner"

    company_code = fields.Char(
        string="Company Code"
    )

    customer_level = fields.Selection(
        [
            ("bronze", "Bronze"),
            ("silver", "Silver"),
            ("gold", "Gold"),
        ],
        string ="Customer Level",
        default="bronze",
    )
    credit_limit= fields.Float(
        string="Credit Limit"
    )