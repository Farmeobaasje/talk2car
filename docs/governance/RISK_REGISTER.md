# Risk Register

Known risks and mitigation strategies.

## Safety Risks
- Voice misactivation: Hotword requires 'Ok Talk2Car'
- Long response while driving: 5-sec limit enforced
- Dangerous commands: Intent filtering + rules

## Privacy Risks
- Audio interception: HTTPS/TLS 1.3 encryption
- Unauthorized access: Android permissions + encryption
- Data breach: Vendor audits + DPIA
- Retention issues: Auto-delete + user deletion

## Technical Risks
- API downtime: Fallback to local TTS/ASR
- Network latency: Timeout + retry logic
- Memory leak: Stress testing + profiling
- Rate limiting: Quota management + backoff

## Compliance Risks
- GDPR non-compliance: DPIA + consent flow
- Safety non-compliance: Safety testing + cert
- Accessibility non-compliance: WCAG 2.2 AA testing

Mitigation Status:
- Completed: Core safety measures
- In Progress: Full GDPR compliance
- Planned: OEM certifications
