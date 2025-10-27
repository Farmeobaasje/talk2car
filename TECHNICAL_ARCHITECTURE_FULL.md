# Technical Architecture - Detailed

Deep dive into Talk2Car components, APIs, and data flows.

## Component Stack

### Audio Input Pipeline
- AudioInputManager: Reads microphone
- AudioProcessor: Format conversion
- 16 kHz, 16-bit mono PCM
- 100ms rolling buffer
- VAD pre-filter
- Feeds to ASR engine

Configuration:
- AUDIO_SAMPLE_RATE=16000
- AUDIO_BUFFER_SIZE_MS=100
- VAD_THRESHOLD=0.5

### ASR Engine
- GoogleSpeechClient: Primary API
- Android SpeechRecognizer: Fallback
- Returns: ASRResult(text, confidence)
- Timeout: 30 seconds
- Retry: 3 attempts

Endpoint: POST https://speech.googleapis.com/v1/speech:recognize

### NLU Layer
- NLUProcessor: Intent extraction
- Intent types: WEATHER, NAVIGATION, CALL, MUSIC, CLIMATE
- Supports entity extraction
- Output: Intent(type, entities, confidence)

### LLM Engine
- OpenAI GPT-4: Primary
- System prompt with safety rules
- Max tokens: 150
- Temperature: 0.7

Endpoint: POST https://api.openai.com/v1/chat/completions

### Safety Intervention
- Rules engine for dangerous intents
- Driving mode enforcement
- Max 5-second response
- Blocks: browse, games, settings

### TTS Engine
- Google Cloud TTS: Primary
- Android TextToSpeech: Fallback
- MP3, 24 kHz mono
- Prosody control

Endpoint: POST https://texttospeech.googleapis.com/v1/text:synthesize

## Data Models

ASRResult:
- text: String
- confidence: Float (0-1.0)
- language: String
- isFinal: Boolean
- timestamp: Long

LLMRequest:
- userMessage: String
- conversationHistory: List
- context: Map
- safetyLevel: String

LLMResponse:
- text: String
- tokens: Int
- model: String
- finishReason: String

## API Contracts

All endpoints use:
- API key in header
- Timeout: 30s default
- Retry: Exponential backoff
- Error codes: 400, 401, 429, 500+
