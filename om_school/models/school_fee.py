from odoo import models, fields, api
from odoo.exceptions import UserError



class SchoolFee(models.Model):
    _name = "school.fee"
    _description = "School Fee"

    receipt_no = fields.Char(
        string="Receipt No",
        required=True,
        readonly=True,
        copy=False,
        default="New",
    )

    student_id = fields.Many2one(
        "school.student",
        string="Student",
        required=True,
    )

    amount = fields.Float(
        string="Amount",
        required=True,
    )

    payment_date = fields.Date(
        string="Payment Date",
        default=fields.Date.today,
    )

    payment_method = fields.Selection([
        ('cash', 'Cash'),
        ('bank', 'Bank Transfer'),
        ('aba', 'ABA'),
    ], string="Payment Method")

    note = fields.Text()

    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ], default='draft', string="Status")

    sale_order_id = fields.Many2one(
        "sale.order",
        string="Quotation",
        readonly=True,
    )
    fee_type_id = fields.Many2one(
        "school.fee.type",
        string="Fee Type",
        required=True,
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("receipt_no", "New") == "New":
                vals["receipt_no"] = self.env["ir.sequence"].next_by_code(
                    "school.fee"
                ) or "New"

        return super().create(vals_list)

    def action_confirm(self):
        self.ensure_one()

        self.state = "confirmed"

        template = self.env.ref(
            "om_school.mail_template_school_fee_approved",
            raise_if_not_found=False,
        )

        if template:
            template.send_mail(self.id, force_send=True)

    def action_complete(self):
        self.write({'state': 'completed'})

    def action_cancel(self):
        self.write({'state': 'cancelled'})

    def action_reset(self):
        self.write({'state': 'draft'})

    def action_create_quotation(self):
        self.ensure_one()

        # Open existing quotation
        if self.sale_order_id:
            return {
                "type": "ir.actions.act_window",
                "res_model": "sale.order",
                "res_id": self.sale_order_id.id,
                "view_mode": "form",
                "target": "current",
            }

        # Validate customer
        if not self.student_id.partner_id:
            raise UserError("Please assign a Customer to this student.")

        # Validate Fee Type
        if not self.fee_type_id:
            raise UserError("Please select a Fee Type.")

        product = self.fee_type_id.product_id

        if not product:
            raise UserError("The selected Fee Type has no Service Product.")

        # Create quotation
        sale_order = self.env["sale.order"].create({
            "partner_id": self.student_id.partner_id.id,
        })

        # Create quotation line
        self.env["sale.order.line"].create({
            "order_id": sale_order.id,
            "product_id": product.id,
            "name": product.name,
            "product_uom_qty": 1,
            "price_unit": self.amount,
        })

        # Link quotation
        self.sale_order_id = sale_order.id

        # Update status
        self.state = "completed"

        # Open quotation
        return {
            "type": "ir.actions.act_window",
            "name": "Quotation",
            "res_model": "sale.order",
            "res_id": sale_order.id,
            "view_mode": "form",
            "target": "current",
        }