ALERT_KEYWORDS = [
    "SUSPICIOUS_ACTIVITY"
]

def detect_suspicious_activity(log_file: str):
    """
    SOC detection rule:
    Detect suspicious activity events from security logs
    """
    alerts = []

    with open(log_file, "r") as f:
        for line in f:
            for keyword in ALERT_KEYWORDS:
                if keyword in line:
                    alerts.append(line.strip())

    return alerts
