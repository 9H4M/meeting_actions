{
    "name": "Meeting Follow-up Actions",
    "version": "12.0.1.0.0",
    "category": "Calendar",
    "summary": "Add follow-up actions tab to calendar meetings",
    "description": """
Meeting Follow-up Actions
=========================

This module adds a new tab in the calendar meeting form view where users can create and manage follow-up todo activities linked to the meeting.

Features:
---------
* New "Follow-up Actions" tab in meeting form
* Create todo activities linked to meetings
* Quick inline editing of actions
* Mark actions as done - they appear in Activity History
* Visual indicators for overdue actions
* Track pending and completed actions
    """,
    "author": "Your Company",
    "website": "https://www.yourcompany.com",
    "depends": ["calendar", "mail"],
    "data": [
        "views/calendar_event_views.xml",
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
    "license": "LGPL-3",
}
