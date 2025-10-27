# Integration Points

External integrations and API references.

## Speech APIs

### Google Cloud Speech API
- Endpoint: speech.googleapis.com
- Auth: API key in header
- Encoding: LINEAR16, 16 kHz
- Language: en-US (default)
- Model: latest_long
- Timeout: 30s
- Cost: 0.01 USD per request

Fallback: Android SpeechRecognizer

## Text-to-Speech APIs

### Google Cloud TTS
- Endpoint: texttospeech.googleapis.com
- Auth: API key in header
- Format: MP3, 24 kHz
- Voices: Neural2 (premium)
- Timeout: 10s
- Cost: 0.0001 USD per 1000 chars

Fallback: Android TextToSpeech

## LLM APIs

### OpenAI GPT-4
- Endpoint: api.openai.com/v1/chat/completions
- Auth: Bearer token
- Model: gpt-4
- Max tokens: 150
- Temperature: 0.7
- Timeout: 30s
- Cost: 0.03 USD per request

## Vehicle APIs

### Android Automotive APIs
- VehicleManager: Vehicle speed
- CarProjectionManager: Display management
- CarAudioManager: Audio routing
- CarInfoManager: Vehicle info

## Analytics (Optional)

### Firebase
- Error tracking
- Performance monitoring
- User metrics
- No PII in events
