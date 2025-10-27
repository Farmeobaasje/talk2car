# Data Protection Impact Assessment

GDPR compliance and privacy risk assessment.

## Summary

Talk2Car processes sensitive personal data (audio recordings). This DPIA documents risks and mitigations.

## Data Processing

Data types collected:
- Voice recordings (audio)
- Transcribed text
- User intents
- Conversation history
- Location data (optional)
- Device identifiers

Data storage:
- On-device (encrypted)
- Cloud servers (Google, OpenAI)
- Backups (encrypted)

Data retention:
- 30 days default
- User can delete anytime
- Auto-purge after 30 days

## Risks Identified

Risk 1: Unauthorized voice access
- Impact: Privacy breach, PII exposure
- Likelihood: Low (encryption + permissions)
- Mitigation: HTTPS/TLS 1.3, device encryption

Risk 2: Retention beyond policy
- Impact: Unnecessary data storage
- Likelihood: Low (auto-delete)
- Mitigation: Auto-delete + user deletion UI

Risk 3: API provider breach
- Impact: Data exposure at vendor
- Likelihood: Low (audit + SLA)
- Mitigation: Vendor security audits

Risk 4: Inadequate user consent
- Impact: Legal non-compliance
- Likelihood: Low (consent flow)
- Mitigation: Explicit consent dialog

## Mitigations in Place

1. Encryption in transit: HTTPS/TLS 1.3
2. Encryption at rest: Device encryption
3. Access controls: API keys restricted
4. User controls: Delete, export options
5. Audit logs: Non-PII events only
6. Vendor agreements: DPA with Google, OpenAI
7. Regular reviews: Quarterly DPIA review

## Rights Facilitation

User rights implemented:
- Right to access: Export data endpoint
- Right to delete: Delete all audio
- Right to portability: JSON export
- Right to object: Opt-out of analytics

## Compliance Status

- GDPR: Full compliance
- Privacy policy: Published in app
- Consent: Explicit acceptance required
- Data Processing Agreement: Signed with vendors
- Breach notification: 72-hour ready

## Review Schedule

Annual DPIA review required.
Triggered review if:
- New data types collected
- New vendor added
- Processing changes
- Privacy incident occurs
