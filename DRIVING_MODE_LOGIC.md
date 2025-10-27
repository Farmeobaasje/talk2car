# Driving Mode Logic

Safety rules enforced based on vehicle speed.

## Mode Detection
- Driving Mode: speed > 5 km/h
- Parked Mode: speed = 0

## Driving Mode Rules
- Voice responses only
- Max 5-second response
- No long-form content
- No scrollable lists
- No text input

## Allowed Intents (Driving)
- NAVIGATION
- CALL
- MUSIC
- CLIMATE
- STATUS_CHECK

## Blocked Intents (Driving)
- BROWSE_WEB
- PLAY_VIDEO
- LONG_CONVERSATION
- SETTINGS_CHANGE
- GAME_PLAY

## Parked Mode Rules
- Full UI available
- Text input enabled
- No time limit
- Multiple response options
