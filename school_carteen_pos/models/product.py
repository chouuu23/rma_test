from odoo import fields, models

class ProductTemplate(models.Model):
    _inherit = "product.template"

    is_canteen_product= fields.Boolean(
        string = "Canteen Product",
        default=False)
