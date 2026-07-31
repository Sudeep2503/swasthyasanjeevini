"""Configuration constants for appointment management."""

DEFAULT_APPOINTMENT_DURATION_MINUTES = 30
WORK_START_HOUR = 9
WORK_END_HOUR = 17
BREAK_START_HOUR = 13
BREAK_END_HOUR = 14
VALID_APPOINTMENT_TYPES = {"Online", "In Person", "Emergency"}
VALID_STATUSES = {"Scheduled", "Confirmed", "Completed", "Cancelled", "Rescheduled", "No Show"}
VALID_PRIORITIES = {"Normal", "Medium", "High", "Emergency"}
