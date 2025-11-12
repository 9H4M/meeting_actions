{
    "name": "Meeting Actions",
    "version": "12.0.1.0.0",
    "category": "Calendar",
    "summary": "Add follow-up actions tab to calendar meetings",
    "description": """
        This module adds a new tab in the calendar meeting form view
        where users can create and manage follow-up todo activities
        linked to the meeting.
    """,
    "author": "Hani Emara",
    "depends": ["calendar", "mail"],
    "data": [
        "views/calendar_event_views.xml",
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
}
