from odoo import models, fields, api


class SchoolBook(models.Model):
    _name = "school.book"
    _description = "School Book"

    name = fields.Char(
        string="Book Title",
        required=True
    )

    isbn = fields.Char(
        string="ISBN"
    )

    author = fields.Char(
        string="Author"
    )

    category = fields.Char(
        string="Category"
    )

    purchase_price = fields.Float(
        string="Purchase Price"
    )

    stock_quantity = fields.Integer(
        string="Stock Quantity",
        default=0,
    )

    active = fields.Boolean(
        default=True
    )

    product_id= fields.Many2one(
        "product.product",
        string="Product",
    )

    @api.model_create_multi
    def create(self, vals_list):
        books = super().create(vals_list)

        for book in books:
            product = self.env["product.product"].create({
                "name": book.name,
                "list_price": book.purchase_price,
                "sale_ok": True,
                "purchase_ok": True,
            })

            book.product_id = product.id

        return books
