# Error Handling Matrix

Error scenarios and recovery strategies.

## ASR Errors

| Error | Cause | User Impact | Recovery |
|-------|-------|------------|----------|
| Timeout | No speech detected | Prompt repeat | Ask to repeat |
| Low confidence | Unclear speech | Uncertainty | Ask for clarification |
| Network error | API unreachable | No response | Retry + fallback |
| Permission denied | Mic not allowed | Complete failure | Request permission |
| Invalid audio | Corrupt data | No recognition | Restart recording |

## LLM Errors

| Error | Cause | User Impact | Recovery |
|-------|-------|------------|----------|
| Timeout | API slow | No response | Retry + fallback |
| Rate limited | Quota exceeded | Delayed response | Queue + backoff |
| Auth failed | Invalid key | Complete failure | Log error, notify |
| Content blocked | Dangerous intent | Blocked action | Offer alternative |
| Model error | LLM crash | No response | Fallback response |

## TTS Errors

| Error | Cause | User Impact | Recovery |
|-------|-------|------------|----------|
| Timeout | API slow | No audio | Retry + Android TTS |
| Network error | Connection lost | No audio | Fallback TTS |
| Invalid input | Empty/null text | Silent failure | Skip if empty |

## Audio Errors

| Error | Cause | User Impact | Recovery |
|-------|-------|------------|----------|
| Mic unavailable | Hardware issue | No input | Notify user |
| Speaker failure | Hardware issue | No output | Notify user |
| Buffer underrun | CPU overload | Audio stutter | Increase buffer |
| Format error | Unsupported codec | Silent failure | Log + skip |

## Network Errors

| Error | Cause | User Impact | Recovery |
|-------|-------|------------|----------|
| No connectivity | WiFi/mobile off | Complete failure | Notify + queue |
| DNS failure | Network issue | No API access | Retry + fallback |
| Certificate error | SSL issue | Connection refused | Log + alert |
| Timeout | Server slow | Delayed response | Retry + backoff |

## Recovery Strategies

### Retry Logic
- First retry: After 1 second
- Second retry: After 2 seconds
- Third retry: After 4 seconds
- Max retries: 3

### Fallbacks
- No ASR: Use Android SpeechRecognizer
- No LLM: Use canned responses
- No TTS: Use Android TextToSpeech
- No network: Use local cache

### User Notification
- Transient error: Automatic retry (silent)
- Persistent error: Notify user with reason
- Blocked action: Offer alternative

### Logging
- All errors logged with timestamp
- Stack traces for crashes
- Network errors with response code
- User actions leading to error
