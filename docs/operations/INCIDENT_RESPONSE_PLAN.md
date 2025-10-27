# Incident Response Plan

Protocol for handling security, safety, and privacy incidents.

## Incident Categories

### Security Incidents
- API key exposure
- Data breach
- Unauthorized access
- Network attack

### Safety Incidents
- Voice misactivation while driving
- Dangerous command execution
- UI distracts driver

### Privacy Incidents
- Audio collection without consent
- Data retention beyond policy
- PII exposure in logs

### Service Incidents
- API outage
- High error rate
- Performance degradation

## Response Protocol

### Immediate (0-1 hour)

1. Detect incident (monitoring alert, user report)
2. Confirm severity (low/medium/high/critical)
3. Assign incident lead
4. Create war room (Slack + video call)
5. Notify stakeholders
6. Begin investigation

### Investigation (1-4 hours)

1. Gather logs and data
2. Determine root cause
3. Identify affected users
4. Assess business impact
5. Develop mitigation plan

### Mitigation (4-24 hours)

1. Deploy hotfix if critical
2. Roll back if needed
3. Implement temporary workaround
4. Communicate with users
5. Monitor for regression

### Recovery (1-7 days)

1. Deploy permanent fix
2. Update documentation
3. Conduct post-mortem
4. Implement preventative measures
5. Publish incident report

## Escalation Path

Level 1: Team lead (notified immediately)
Level 2: Engineering manager (if critical)
Level 3: Director (if user-impacting)
Level 4: Executive (if widespread/public)

## Communication

### Internal
- War room chat
- Status updates every 30 minutes
- Post-mortem within 24 hours

### External
- User notification (if affected)
- Public status page
- Transparency about impact
- Timeline for resolution

## Examples

### Incident: API Key Exposure
1. Detect in GitHub (public commit)
2. Immediately rotate key
3. Audit for usage
4. Notify users (if accessed)
5. Post-mortem: Add commit hooks to prevent

### Incident: High Crash Rate
1. Detect crash spike (10x normal)
2. Identify recent deploy
3. Roll back to previous version
4. Investigate root cause
5. Test fix before re-deploy

### Incident: Voice Misactivation
1. Detect spike in false positives
2. Review trigger recordings
3. Adjust hotword sensitivity
4. Test with real devices
5. Roll out update

## Post-Mortem Template

What went wrong?
Why did it happen?
What systems and processes failed?
What will we do to prevent recurrence?
Action items (owner, deadline)
