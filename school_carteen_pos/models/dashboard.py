# from odoo import api, fields, models
#
#
# class SchoolCanteenDashboard(models.Model):
#     _name = "school.canteen.dashboard"
#     _description = "School Canteen Dashboard"
#
#     name = fields.Char(default="Dashboard")
#
#     total_products = fields.Integer(
#         string="Products",
#         compute="_compute_dashboard",
#     )
#
#     total_vendors = fields.Integer(
#         string="Vendors",
#         compute="_compute_dashboard",
#     )
#
#     total_purchase_orders = fields.Integer(
#         string="Purchase Orders",
#         compute="_compute_dashboard",
#     )
#
#     total_vendor_bills = fields.Integer(
#         string="Vendor Bills",
#         compute="_compute_dashboard",
#     )
#
#     @api.depends()
#     def _compute_dashboard(self):
#         Product = self.env["product.template"]
#         Vendor = self.env["res.partner"]
#         Purchase = self.env["purchase.order"]
#         Bill = self.env["account.move"]
#
#         for rec in self:
#             rec.total_products = Product.search_count([])
#
#             rec.total_vendors = Vendor.search_count([
#                 ("supplier_rank", ">", 0)
#             ])
#
#             rec.total_purchase_orders = Purchase.search_count([])
#
#             rec.total_vendor_bills = Bill.search_count([
#                 ("move_type", "=", "in_invoice")
#             ])