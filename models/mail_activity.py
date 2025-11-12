from odoo import models, fields


class MailActivity(models.Model):
    _inherit = "mail.activity"

    calendar_event_id = fields.Many2one(
        "calendar.event", string="Related Meeting", ondelete="cascade", index=True
    )

    def action_done(self):
        """Mark activity as done - it will be logged in the meeting's chatter"""
        # Store meeting reference and info before deletion
        for activity in self:
            if activity.calendar_event_id:
                meeting = activity.calendar_event_id
                activity_summary = activity.summary or activity.activity_type_id.name

                # Mark as done (this will delete the activity and create a message)
                super(MailActivity, activity).action_done()

                # Add additional note to meeting
                meeting.message_post(
                    body="<b>Follow-up action completed:</b> %s" % activity_summary,
                    subject="Follow-up Action Completed",
                    subtype_id=self.env.ref("mail.mt_note").id,
                )

        # Return False to prevent view switching and just close/refresh
        return {"type": "ir.actions.act_window_close"}
