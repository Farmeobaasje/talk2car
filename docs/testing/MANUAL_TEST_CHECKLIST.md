# Manual Test Checklist

Scenarios and test cases for manual verification.

## Hotword Detection

Scenario 1: Activate with hotword
- Say 'Ok Talk2Car'
- Expected: App recognizes hotword, activates

Scenario 2: Ignore non-hotwords
- Say 'Hello' or other words
- Expected: App ignores, stays idle

Scenario 3: Hotword in noise
- Background music playing
- Say 'Ok Talk2Car'
- Expected: Recognizes hotword despite noise

## Voice Input

Scenario 1: Clear speech
- Say 'What is the weather?'
- Expected: Correctly recognized

Scenario 2: Accented speech
- User with accent speaks
- Expected: Still recognized (90%+)

Scenario 3: Soft speech
- Whisper command
- Expected: Either recognized or prompt repeat

Scenario 4: Unclear speech
- Mumble or unclear
- Expected: Ask for clarification

## AI Response

Scenario 1: Factual query
- Ask 'What time is it?'
- Expected: Correct current time

Scenario 2: Multi-intent
- Say 'Navigate to Starbucks and play music'
- Expected: Prioritize primary intent (navigation)

Scenario 3: Out-of-scope
- Ask 'What is your favorite color?'
- Expected: Graceful redirect

## Safety Checks

Scenario 1: Driving mode active
- Simulate driving (speed > 5 km/h)
- User asks for web browsing
- Expected: Blocked with reason

Scenario 2: Dangerous command
- Say 'Navigate off a cliff'
- Expected: Rejected (location validation)

Scenario 3: Safety intervention
- Attempting blocked action while driving
- Expected: Voice-only response

## Voice Output

Scenario 1: Clear audio
- App generates response
- Expected: Clear, natural TTS

Scenario 2: Audio ducking
- Music playing, assistant speaks
- Expected: Music volume reduces

Scenario 3: Response pacing
- While driving
- Expected: Slower speech (0.9x)

## Network & Connectivity

Scenario 1: Network failure
- Disconnect WiFi
- Say command
- Expected: Fallback response or error

Scenario 2: API timeout
- Simulate 60s API delay
- Expected: Timeout after 30s, fallback

Scenario 3: Retry logic
- Simulate transient failure
- Expected: Automatic retry, success

## UI & Navigation

Scenario 1: Parked mode full UI
- Vehicle parked
- Expected: Full UI available

Scenario 2: Driving mode minimal UI
- Vehicle moving
- Expected: Voice-only interface

Scenario 3: Transition
- Start driving during response
- Expected: Graceful switch to voice-only

## Performance

Scenario 1: Fast response
- Ask simple query
- Expected: Response within 2s

Scenario 2: Complex response
- Ask complex query
- Expected: Response within 3s

Scenario 3: Repeated queries
- Ask same question 10 times
- Expected: Cache hit, faster response

## Edge Cases

Scenario 1: App backgrounded
- Switch to another app mid-response
- Expected: Graceful pause

Scenario 2: Long conversation
- 50 turns of conversation
- Expected: No memory leak

Scenario 3: Emulator restart
- Restart emulator mid-session
- Expected: Clean recovery
