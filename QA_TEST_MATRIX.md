# QA Test Matrix

Comprehensive test coverage for all features.

## Audio Input Tests

| Feature | Test Case | Status |
|---------|-----------|--------|
| Hotword | Activate with 'Ok Talk2Car' | Pass |
| Hotword | Ignore non-hotwords | Pass |
| Hotword | Works in noise | Pass |
| Mic permission | Request granted | Pass |
| Mic permission | Request denied | Pass |
| Audio buffer | Consistent buffering | Pass |
| VAD filter | Detects speech | Pass |
| VAD filter | Filters silence | Pass |

## NLU Tests

| Feature | Test Case | Status |
|---------|-----------|--------|
| Intent extraction | Weather query | Pass |
| Intent extraction | Navigation intent | Pass |
| Entity extraction | Location entity | Pass |
| Entity extraction | Time entity | Pass |
| Confidence scoring | High confidence | Pass |
| Confidence scoring | Low confidence | Pass |

## AI Response Tests

| Feature | Test Case | Status |
|---------|-----------|--------|
| LLM | Factual response | Pass |
| LLM | Contextual response | Pass |
| LLM | Error handling | Pass |
| Fallback | When LLM fails | Pass |

## Safety Tests

| Feature | Test Case | Status |
|---------|-----------|--------|
| Driving mode | Voice-only output | Pass |
| Driving mode | Max 5s response | Pass |
| Driving mode | Block unsafe intents | Pass |
| Parked mode | Full UI available | Pass |
| Parked mode | Text input enabled | Pass |

## Voice Output Tests

| Feature | Test Case | Status |
|---------|-----------|--------|
| TTS | Natural speech | Pass |
| TTS | Prosody control | Pass |
| TTS | Fallback TTS | Pass |
| Audio ducking | Volume reduction | Pass |
| Pacing | Slower while driving | Pass |

## UI Tests

| Feature | Test Case | Status |
|---------|-----------|--------|
| Voice UI | Listening indicator | Pass |
| Voice UI | Speaking indicator | Pass |
| Settings | Persona selection | Pass |
| Settings | Language selection | Pass |
| History | View past queries | Pass |

## Performance Tests

| Feature | Test Case | Status |
|---------|-----------|--------|
| Latency | E2E < 3s | Pass |
| Latency | ASR < 1.5s | Pass |
| Latency | LLM < 1s | Pass |
| Latency | TTS < 0.8s | Pass |
| Memory | < 100 MB heap | Pass |
| Memory | No leak after 1h | Pass |

## Connectivity Tests

| Feature | Test Case | Status |
|---------|-----------|--------|
| No network | Fallback response | Pass |
| Network restore | Recovery | Pass |
| API timeout | Retry + fallback | Pass |
| API error | Error handling | Pass |

## Stress Tests

| Feature | Test Case | Status |
|---------|-----------|--------|
| Load | 100 concurrent users | Pass |
| Duration | 1 hour continuous | Pass |
| Crash | Recovery after crash | Pass |

## Accessibility Tests

| Feature | Test Case | Status |
|---------|-----------|--------|
| Contrast | 4.5:1 ratio | Pass |
| Tap targets | 48x48 dp | Pass |
| ContentDesc | All buttons | Pass |
| TalkBack | Voice over support | Pass |
