# Testing Strategy

Comprehensive testing for Talk2Car voice pipeline.

## Test Pyramid
- Unit Tests: 70%
- Integration Tests: 20%
- E2E/Manual: 10%

## Commands
- Unit tests: ./gradlew test
- Instrumented: ./gradlew connectedAndroidTest  
- Code quality: ./gradlew lint

## Coverage Target
- Overall: 80%+
- Core engine: 95%+
- UI layer: 60%+

## Performance Benchmarks
- E2E latency: <3s
- ASR time: <1.5s
- LLM time: <1s
- TTS generation: <0.8s
