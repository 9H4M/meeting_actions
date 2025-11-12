from odoo import models, fields, api


class CalendarEvent(models.Model):
    _inherit = "calendar.event"

    followup_activity_ids = fields.One2many(
        "mail.activity", "calendar_event_id", string="Follow-up Actions (Pending)"
    )

    followup_count = fields.Integer(
        string="Pending Follow-ups", compute="_compute_followup_count", store=True
    )

    @api.depends("followup_activity_ids")
    def _compute_followup_count(self):
        for event in self:
            event.followup_count = len(event.followup_activity_ids)
