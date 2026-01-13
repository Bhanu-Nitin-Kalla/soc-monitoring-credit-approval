from detections import detect_suspicious_activity

LOG_FILE = "security_events.log"

def main():
    alerts = detect_suspicious_activity(LOG_FILE)

    if alerts:
        print("🚨 ALERTS DETECTED 🚨")
        for alert in alerts:
            print(alert)
    else:
        print("✅ No suspicious activity detected")

if __name__ == "__main__":
    main()
