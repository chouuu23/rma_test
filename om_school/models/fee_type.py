from odoo import models, fields

class SchoolFeeType(models.Model):
    _name = "school.fee.type"
    _description = "School Fee Type"

    name = fields.Char(required=True)

    product_id = fields.Many2one(
        "product.product",
        string="Service Product",
        required=True,
    )

    description = fields.Text()
    active = fields.Boolean(default=True)