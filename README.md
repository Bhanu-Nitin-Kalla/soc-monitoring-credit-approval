# soc-monitoring-credit-approval
SOC-style security monitoring, detection, and incident investigation for a credit approval system handling sensitive financial and PII data.


# SOC Monitoring & Security Analysis for Credit Approval Systems

## Project Overview
This project simulates how a Security Operations Center (SOC) monitors, detects, and investigates security events in a credit card application approval system.

The system processes sensitive financial and personally identifiable information (PII), making it a high-value target for misuse, fraud, and insider threats.  
This project focuses on **security visibility, detection, and incident analysis**, not on machine learning performance.

---

## System Description
The simulated system ingests credit card application data and produces approve/reject decisions.  
From a security perspective, this system must be protected against:
- Unauthorized data access
- Abuse of decision logic
- Data leakage and manipulation
- Insider and external threats

---

## Security-Relevant Data
The system handles:
- Applicant PII (names, contact details, identifiers)
- Financial attributes (income, credit-related data)
- Decision outputs (approval or rejection)

All of these require monitoring and auditability.

---

## Threat Scenarios (SOC Focus)
This project considers realistic SOC-relevant threat scenarios, including:
- Unauthorized access to sensitive applicant data
- Abnormal spikes in application rejections or approvals
- Potential insider misuse of application data
- Data integrity issues and poisoning attempts

---

## Security Monitoring & Logging
The project emphasizes:
- Application access logs
- Data access events
- Decision logging (approve / reject outcomes)
- Error and anomaly logging

These logs are designed to support SOC investigation workflows.

---

## Detection & Alerting Strategy
Example detection logic includes:
- Repeated failed or abnormal application patterns
- Access to sensitive data outside expected usage patterns
- Sudden changes in approval rates
- Missing or malformed data indicating tampering

Alerts are mapped to security risk rather than system errors.

---

## Incident Investigation Approach
For each alert, the SOC analyst investigates:
1. What happened?
2. When did it happen?
3. What data or system was affected?
4. What evidence exists in the logs?
5. What is the likely root cause?

---

## Skills Demonstrated
This project demonstrates skills relevant to:
- SOC Analyst (Tier 1 / Tier 2)
- Security Analyst (Blue Team)

Including:
- Security logging and telemetry analysis
- Detection logic and alert triage
- Incident investigation methodology
- Risk-based security thinking
- Clear security documentation

---

## Disclaimer
This project is a simulation for educational and portfolio purposes.  
It does not represent a real banking system or production environment.


---

## SOC Detection & Incident Response

This project includes:
- MITRE ATT&CK–mapped detections
- SOC-style alerting logic
- Incident response playbooks for analyst investigation

The project simulates how SOC analysts detect, triage, and investigate suspicious activity in systems handling sensitive financial and PII data.


