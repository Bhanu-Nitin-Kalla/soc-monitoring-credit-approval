import logging

logging.basicConfig(
    filename="security_events.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

def log_event(event_type: str, user: str, details: str, severity: str = "INFO"):
    """
    SOC-style security event logging
    """
    message = f"EVENT={event_type} | USER={user} | DETAILS={details}"

    if severity.upper() == "WARNING":
        logging.warning(message)
    elif severity.upper() == "ERROR":
        logging.error(message)
    else:
        logging.info(message)
