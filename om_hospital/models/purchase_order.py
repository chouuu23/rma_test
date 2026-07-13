from odoo import models, fields


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    approval_status = fields.Selection(
        [
            ("pending", "Pending"),
            ("approved", "Approved"),
            ("rejected", "Rejected"),
        ],
        string="Approval Status",
        default="pending",
    )

    approved_by = fields.Many2one(
        "res.users",
        string="Approved By"
    )

    approval_date = fields.Datetime(
        string="Approval Date"
    )

    approval_note = fields.Text(
        string="Approval Note"
    )

    def action_approve(self):
        self.write({
            "approval_status": "approved",
            "approved_by": self.env.user.id,
            "approval_date": fields.Datetime.now(),
        })

    def action_reject(self):
        self.write({
            "approval_status": "rejected",
            "approved_by": self.env.user.id,
            "approval_date": fields.Datetime.now(),
        })

    def action_reset_pending(self):
        self.write({
            "approval_status": "pending",
            "approved_by": False,
            "approval_date": False,
        })