# Message Flows - Detailed

Technical schema of ASR -> NLP -> LLM -> TTS -> Output.

## Request Flow

User says: 'What is the weather?'
    |
    v
AudioInputManager
- Capture PCM audio
- Buffer: 100ms chunks
    |
    v
VAD Filter
- Detect speech
- Remove silence
    |
    v
ASRRepository
- Google Cloud Speech API
- Input: PCM audio
- Output: 'what is the weather'
- Confidence: 0.95
    |
    v
NLUProcessor
- Intent: WEATHER
- Entities: location='current'
- Confidence: 0.9
    |
    v
SafetyInterventionRules
- Check driving mode
- Check allowed intents
- Decision: ALLOW
    |
    v
LLMRepository
- Input: 'what is the weather'
- System prompt: safety rules
- Model: GPT-4
- Output: 'It is sunny and 72...'
    |
    v
TTSRepository
- Input text: 'It is sunny...'
- Voice: en-US-Neural2-C
- Rate: 0.9x (if driving)
- Output: MP3 audio
    |
    v
AudioOutputManager
- ExoPlayer streams audio
- Audio ducking applied
- Play through speaker
    |
    v
User hears: 'It is sunny and 72 degrees'

Total flow time: 2-3 seconds
