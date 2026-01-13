from security_logging.security_logger import log_event

# Normal activity
log_event(
    event_type="DATA_ACCESS",
    user="app_user_01",
    details="Accessed credit application dataset",
    severity="INFO"
)

log_event(
    event_type="DECISION",
    user="app_user_01",
    details="Application rejected due to risk score",
    severity="INFO"
)

# Suspicious activity
log_event(
    event_type="SUSPICIOUS_ACTIVITY",
    user="unknown_user",
    details="Multiple rapid access attempts detected",
    severity="WARNING"
)
