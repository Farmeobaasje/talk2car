# State Machine Definitions

Conversation agent states and driving mode states.

## Conversation State Machine

States:
- IDLE: Waiting for hotword
- LISTENING: Recording voice input
- PROCESSING: ASR + NLU + LLM
- SPEAKING: Playing TTS response
- ERROR: Error state

Transitions:
IDLE -> LISTENING (hotword detected)
LISTENING -> PROCESSING (voice detected)
PROCESSING -> SPEAKING (response ready)
SPEAKING -> IDLE (response complete)
ANY -> ERROR (exception)
ERROR -> IDLE (user retry or timeout)

## Driving State Machine

States:
- PARKED: Vehicle speed = 0
- DRIVING: Vehicle speed > 5 km/h

Transitions:
PARKED -> DRIVING (speed increased)
DRIVING -> PARKED (speed decreased)

Side effects:
PARKED -> DRIVING:
- Switch to voice-only UI
- Reduce response time (max 5s)
- Block unsafe intents
- Hide scrollable content

DRIVING -> PARKED:
- Restore full UI
- Remove time limits
- Enable all intents
- Show cached results
