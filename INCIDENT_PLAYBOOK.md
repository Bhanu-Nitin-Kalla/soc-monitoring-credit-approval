# Incident Response Playbook: Suspicious Activity Detection

## Alert Name
Suspicious Activity – Multiple Rapid Access Attempts

## Alert Description
This alert is triggered when repeated access attempts are detected within a short time window, indicating potential brute-force or unauthorized access activity.

---

## MITRE ATT&CK Mapping
- **T1110 – Brute Force**
- **T1078 – Valid Accounts (Attempted)**
- **T1046 – Network Service Discovery (Potential Pre-Attack Behavior)**

---

## Alert Severity
**Medium → High**  
Severity may be elevated if activity persists or targets privileged accounts.

---

## SOC Analyst Investigation Steps

### 1. Initial Triage
- Confirm alert timestamp
- Identify affected user account(s)
- Validate source of activity (known vs unknown user)

### 2. Log Review
- Review `security_events.log`
- Identify frequency and pattern of access attempts
- Check for escalation from INFO → WARNING → ERROR events

### 3. Scope Assessment
- Determine if multiple users are targeted
- Check if access attempts span multiple timestamps
- Identify repeated failures or anomalies

### 4. Impact Assessment
- Was access successful?
- Was sensitive data accessed?
- Is there evidence of lateral movement?

### 5. Containment Actions
- Temporarily disable affected account if needed
- Block suspicious source identifiers (if applicable)
- Increase monitoring on related systems

### 6. Escalation Criteria
Escalate to Tier 2 / Incident Response if:
- Access attempts continue
- Privileged accounts are targeted
- Multiple systems show similar activity

---

## Lessons Learned
- Improve detection thresholds
- Enhance alert correlation
- Consider account lockout policies
