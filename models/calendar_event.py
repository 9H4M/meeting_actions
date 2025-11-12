from odoo import models, fields, api


class CalendarEvent(models.Model):
    _inherit = "calendar.event"

    followup_activity_ids = fields.One2many(
        "mail.activity",
        "calendar_event_id",
        string="Follow-up Actions",
        domain=[("activity_type_id.category", "=", "default")],
    )

    followup_count = fields.Integer(
        string="Follow-up Count", compute="_compute_followup_count", store=True
    )

    @api.depends("followup_activity_ids")
    def _compute_followup_count(self):
        for event in self:
            event.followup_count = len(event.followup_activity_ids)
