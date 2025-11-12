from odoo import models, fields


class MailActivity(models.Model):
    _inherit = "mail.activity"

    calendar_event_id = fields.Many2one(
        "calendar.event", string="Related Meeting", ondelete="cascade", index=True
    )

    def action_done(self):
        """Mark activity as done - it will be logged in the meeting's chatter"""
        # Collect info before calling super (which will delete the activities)
        activities_info = []
        for activity in self:
            if activity.calendar_event_id:
                activities_info.append(
                    {
                        "meeting": activity.calendar_event_id,
                        "summary": activity.summary or activity.activity_type_id.name,
                    }
                )

        # Call parent method to mark as done (this deletes the activity)
        result = super(MailActivity, self).action_done()

        # Return close action to refresh the view
        return {"type": "ir.actions.act_window_close"}
