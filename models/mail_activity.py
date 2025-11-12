from odoo import models, fields, api


class MailActivity(models.Model):
    _inherit = "mail.activity"

    calendar_event_id = fields.Many2one(
        "calendar.event", string="Related Meeting", ondelete="cascade", index=True
    )
