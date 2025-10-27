# Safety Intervention Rules

Rules engine for blocking dangerous or distracting intents.

## Intent Filtering

### Allowed Intents (Driving)
- NAVIGATION: Route planning
- CALL: Make/receive calls
- MUSIC: Play/control music
- CLIMATE: Adjust temperature/AC
- STATUS: Time, weather, battery

### Blocked Intents (Driving)
- BROWSE_WEB: Web browsing
- PLAY_VIDEO: Video playback
- GAME: Game commands
- SETTINGS_CHANGE: System settings
- LONG_FORM: Articles, stories > 100 words

## Response Length Limits

While driving:
- Max response: 50 words
- Max speaking time: 5 seconds
- No lists > 3 items

While parked:
- No length limit
- Full UI available

## Context-Aware Rules

Rule: Driving mode detection
IF vehicle_speed > 5 km/h
  THEN apply_driving_constraints()

Rule: Dangerous navigation
IF intent == NAVIGATION AND location_unmapped
  THEN block_and_explain()

Rule: No distraction while moving
IF vehicle_speed > 0 AND response_time > 5s
  THEN interrupt_and_summarize()

## Override Conditions

Can override safety rules if:
- Emergency detected (911, SOS)
- User explicitly permits (settings)
- Parked mode confirmed (zero speed)

## Enforcement Points

Safety checks run at:
1. Intent extraction (NLU)
2. Response generation (LLM)
3. Audio output (before TTS)
4. UI display (before rendering)

If blocked at any point: Stop flow + notify user

## Audit Trail

All safety decisions logged:
- Timestamp
- User command
- Intent detected
- Safety rule triggered
- Action taken
- User response

For compliance review and debugging.
