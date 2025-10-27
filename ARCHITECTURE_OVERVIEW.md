# Architecture Overview

Talk2Car follows a clean MVI architecture for voice-first automotive interaction.

## Layers
- Presentation: UI components
- Domain: UseCases
- Data: Repositories  
- Core: Engines (ASR, LLM, TTS)

## Modules
- mobile: Phone app
- automotive: Automotive OS app
- shared: Core + domain + data

See TECHNICAL_ARCHITECTURE_FULL.md for details.
