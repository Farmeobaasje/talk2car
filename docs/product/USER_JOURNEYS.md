# User Journeys

Example interactions and use flows.

## Journey 1: Parked Mode Query

Context: Car parked, driver has time

User: 'Ok Talk2Car, what are flights to NYC?'
System: Interprets intent (TRAVEL_INFO)
System: Checks safety (OK - parked)
System: Queries LLM
System: Returns multi-option UI
Result: User sees options and chooses flight

## Journey 2: Driving Navigation

Context: Car driving, voice-only

User: 'Navigate to the nearest gas station'
System: Intent = NAVIGATION
System: Checks driving mode (ENFORCE)
System: Queries LLM with constraints
System: Returns: 'Starting navigation to Shell station, 2 miles away'
System: Plays TTS (voice only)
Result: Navigation starts, map updates when parked

## Journey 3: Error Recovery

Context: Driving, bad speech recognition

User: (Mumbles unclear)
System: ASR confidence = 0.4 (too low)
System: Asks: 'I did not catch that. Could you repeat?'
User: Speaks clearly
System: ASR confidence = 0.92 (OK)
Result: Normal conversation continues

## Journey 4: Safety Intervention

Context: Driving, dangerous request

User: 'Browse the web'
System: Intent = BROWSE_WEB (blocked)
System: Safety check fails
System: Returns: 'Web browsing is not available while driving'
Result: User offered safe alternative or reminder
