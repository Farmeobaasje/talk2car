# Monitoring Setup

Telemetry, crash analytics, and performance monitoring.

## Metrics Collected

### Audio Pipeline Metrics
- ASR latency (milliseconds)
- ASR confidence score (0-1.0)
- LLM latency (milliseconds)
- TTS generation time (milliseconds)
- E2E latency (milliseconds)
- Total requests processed

### Error Metrics
- ASR failures per 1000 requests
- LLM API failures per 1000 requests
- TTS API failures per 1000 requests
- Network timeouts
- Authentication failures

### User Engagement
- Active users per day
- Sessions per user
- Intents handled
- User satisfaction rating

### Device Metrics
- RAM usage
- CPU usage
- Battery drain
- Network bandwidth
- Audio buffer underruns

## Crash Analytics

### Firebase Crashlytics Integration
- Captures crashes and ANRs
- Non-fatal exception tracking
- Custom error logging
- No PII in crash logs

Key metrics:
- Crash-free sessions %
- Crashes per 1000 users
- Top crash signatures

## Performance Monitoring

### Android Profiler
- Monitor during testing
- Profile memory leaks
- Identify CPU hot spots
- Track frame drops

### APK Budget Sentinel
- Method count monitoring
- APK size tracking
- Dependency analysis

## Alerting

Critical thresholds:
- ASR failures > 5%
- E2E latency > 5 seconds
- Crash rate > 1%
- Network availability < 95%

Alert destinations:
- Slack channel
- Email notifications
- Dashboard

## Dashboards

Via Firebase Console:
- Crash analytics
- Performance monitoring
- User engagement
- Custom events
