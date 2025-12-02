# -*- coding: utf-8 -*-
"""
Care AI Agent Integration - Frappe App Hooks
"""

app_name = "care_ai_integration"
app_title = "Care AI Integration"
app_publisher = "rogerboy38"
app_description = "ERPNext integration with AI Caregiver Agent backend"
app_email = "rogerboy38@github.com"
app_license = "MIT"
app_version = "0.0.1"

# Required apps
required_apps = ["frappe", "erpnext"]

# Document Events
doc_events = {
    # Custom Care Medication doctype
    "Care Medication": {
        "after_insert": "care_ai_integration.integrations.medication.after_insert",
        "on_update": "care_ai_integration.integrations.medication.on_update",
        "on_trash": "care_ai_integration.integrations.medication.on_trash",
    },
    # Patient Appointment (ERPNext Healthcare or custom)
    "Patient Appointment": {
        "after_insert": "care_ai_integration.integrations.appointment.after_insert",
        "on_update": "care_ai_integration.integrations.appointment.on_update",
        "on_cancel": "care_ai_integration.integrations.appointment.on_cancel",
    },
    # Custom Health Metric doctype
    "Care Health Metric": {
        "after_insert": "care_ai_integration.integrations.health_metric.after_insert",
    },
    # Emergency Event doctype
    "Care Emergency Event": {
        "after_insert": "care_ai_integration.integrations.emergency.after_insert",
    },
}

# Scheduled Tasks
scheduler_events = {
    "cron": {
        # Sync medication reminders from backend every hour
        "0 * * * *": [
            "care_ai_integration.tasks.sync.sync_medication_reminders"
        ],
        # Check for missed appointments every 30 minutes
        "*/30 * * * *": [
            "care_ai_integration.tasks.sync.check_missed_appointments"
        ],
    },
    "daily": [
        "care_ai_integration.tasks.reports.generate_daily_health_report"
    ],
}

# Whitelisted methods (API endpoints)
# These can be called from frontend via frappe.call()
# Example: frappe.call({method: 'care_ai_integration.api.get_patient_summary', args: {patient_id: 'xyz'}})

# Override standard hooks
override_whitelisted_methods = {
    # Override ERPNext patient methods if needed
}

# Fixtures - default data to be installed
fixtures = [
    {
        "dt": "Custom Field",
        "filters": [
            [
                "name",
                "in",
                [
                    # Custom fields added to ERPNext doctypes
                    "Patient-care_ai_agent_id",
                    "Patient Appointment-care_ai_agent_id",
                ]
            ]
        ]
    }
]

# Website settings
website_route_rules = []

# Additional navigation
# after_install = "care_ai_integration.install.after_install"
