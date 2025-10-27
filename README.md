# 🚘 TALK2CAR — Voice Assistant for Android Automotive

**Talk2Car** is an enterprise-grade voice assistant application designed specifically for Android Automotive environments. It enables drivers to interact with their vehicles through natural language, combining advanced speech recognition, AI processing, and text-to-speech synthesis with automotive-specific safety constraints.

## 🎯 Core Purpose

- **Voice-first interaction** during driving (handsfree, eyes-off-road safe)
- **Context-aware responses** leveraging LLM-based conversational AI
- **Parked-mode UI** for extended interactions and settings
- **Automotive compliance** with AOSP guidelines, safety standards, and privacy regulations

## 🧭 Quick Navigation

### 🚀 For Developers
- **[QUICK_START_DEVELOPER.md](docs/onboarding/QUICK_START_DEVELOPER.md)** — 10-minute setup guide
- **[DEVELOPMENT_SETUP.md](docs/onboarding/DEVELOPMENT_SETUP.md)** — Detailed environment configuration
- **[GETTING_STARTED_DEVELOPER.md](docs/onboarding/GETTING_STARTED_DEVELOPER.md)** — Full onboarding with audio pipeline
- **[IDE_SETUP_SHORTCUTS.md](docs/onboarding/IDE_SETUP_SHORTCUTS.md)** — Voice debugging workflow

### 🏗️ Architecture & Design
- **[ARCHITECTURE_OVERVIEW.md](architecture/ARCHITECTURE_OVERVIEW.md)** — High-level system design
- **[TECHNICAL_ARCHITECTURE_FULL.md](architecture/TECHNICAL_ARCHITECTURE_FULL.md)** — Detailed component diagrams
- **[MODULE_INDEX.md](architecture/MODULE_INDEX.md)** — All modular components
- **[DESIGN_PATTERNS.md](architecture/DESIGN_PATTERNS.md)** — MVI, Repository, Use Cases patterns

### 🎙️ Voice & AI
- **[VOICE_UI_GUIDELINES.md](docs/voice-ai/VOICE_UI_GUIDELINES.md)** — Persona, tone, pacing
- **[PROMPT_DESIGN_STRATEGY.md](docs/voice-ai/PROMPT_DESIGN_STRATEGY.md)** — LLM prompt engineering
- **[CONVERSATION_STATE_MACHINE.md](docs/voice-ai/CONVERSATION_STATE_MACHINE.md)** — State flows and recovery

### 🔒 Safety & Compliance
- **[AUTOMOTIVE_COMPLIANCE_GUIDE.md](docs/safety/AUTOMOTIVE_COMPLIANCE_GUIDE.md)** — AOSP/Safety standards
- **[DRIVING_MODE_LOGIC.md](docs/safety/DRIVING_MODE_LOGIC.md)** — Voice-only vs. parked-mode rules
- **[SECURITY_PRIVACY.md](docs/safety/SECURITY_PRIVACY.md)** — Audio privacy, GDPR compliance

### 🧪 Testing & Operations
- **[TESTING_STRATEGY.md](docs/testing/TESTING_STRATEGY.md)** — Unit, integration, UX evaluation
- **[MONITORING_SETUP.md](docs/operations/MONITORING_SETUP.md)** — Telemetry & crash analytics

---

## 🏗️ Project Structure

```
Talk2Car/
├── mobile/                 # Android phone app (companion)
├── automotive/             # Android Automotive app (primary)
├── shared/                 # Shared Kotlin/Android modules
├── docs/                   # Documentation (onboarding, safety, testing, operations)
├── architecture/           # System architecture & design docs
├── .zencoder/              # ZenCoder governance & phase tracking
└── gradle/                 # Gradle configuration & version catalog
```

## 🛠️ Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Mobile Framework** | Kotlin + Android 12+ / Automotive OS | Primary app |
| **Architecture** | MVI (Model-View-Intent) + Repository pattern | Clean architecture |
| **Speech Recognition (ASR)** | Google Cloud Speech API + on-device fallback | Audio input |
| **Text-to-Speech (TTS)** | Google Cloud TTS + native Android TTS | Audio output |
| **LLM** | OpenAI GPT-4 (primary) + fallback LLM | Natural language processing |
| **State Management** | ViewModel + LiveData / StateFlow | Reactive UI state |
| **Audio Pipeline** | ExoPlayer + custom buffers + latency control | Audio processing |
| **Connectivity** | OkHttp3 + retry logic | API communication |
| **Local Storage** | SharedPreferences + Room | Settings & cache |

## 📋 Build & Run

### Prerequisites
- Android Studio Narwhal (2025.1+)
- Android SDK 34+
- Automotive Emulator with OS 14+
- API Keys: Google Cloud Speech, Google Cloud TTS, OpenAI API
- Kotlin 1.9+

### Quick Build
```bash
./gradlew clean build
```

### Run on Automotive Emulator
```bash
./gradlew :automotive:installDebug
adb shell am start -n com.talk2car.automotive/com.talk2car.automotive.ui.MainActivity
```

### Run Tests
```bash
./gradlew test                  # Unit tests
./gradlew connectedAndroidTest  # Instrumented tests
./gradlew lint                  # Code quality
```

## 🚀 Getting Started

1. **[Read QUICK_START_DEVELOPER.md](docs/onboarding/QUICK_START_DEVELOPER.md)** (10 minutes)
2. **[Set up environment](docs/onboarding/DEVELOPMENT_SETUP.md)** (API keys, emulator)
3. **[Understand architecture](architecture/ARCHITECTURE_OVERVIEW.md)** (how it works)
4. **[Build & test](docs/testing/TESTING_STRATEGY.md)** (verify setup)

## 🎯 Key Features

### 🎤 Voice Input
- Hotword detection ("Ok Talk2Car")
- Real-time speech-to-text with confidence scoring
- Multi-language support (EN, DE, FR, NL)
- Noise-robust audio processing

### 🤖 AI Processing
- Context-aware conversational AI (GPT-4 backed)
- Safety interventions (no distractions while driving)
- Persona-based responses ("coach", "friend", "informative")
- Multi-turn conversation memory

### 🔊 Voice Output
- Natural TTS with prosody control
- Dynamic pacing (slower when driving)
- Fallback to system TTS
- Audio ducking for navigation signals

### 🚗 Automotive Integration
- Vehicle speed detection (driving vs. parked)
- Voice-only UI above 5 km/h
- Full UI in parked mode
- Climate, media, navigation app control

### 🔒 Safety & Privacy
- WCAG 2.2 AA accessibility
- End-to-end encrypted audio transmission
- GDPR-compliant consent flows
- DPIA (Data Protection Impact Assessment) documentation

---

## 📚 Documentation Categories

1. **Core & Onboarding** — README, quick starts, setup guides
2. **Architecture & System Design** — Technical diagrams, data flows, patterns
3. **Voice & AI Experience** — UI guidelines, prompt strategy, conversation flows
4. **AI & ML Engineering** — Model integration, monitoring, evaluation
5. **Automotive Compliance & Safety** — Driving mode rules, DPIA, security
6. **Testing & Quality Assurance** — Testing strategy, QA matrix, performance
7. **Operations, Monitoring & Runbooks** — Monitoring setup, troubleshooting, CI/CD
8. **Governance, Risk & Legal** — Risk register, GDPR, licensing, ethics
9. **Roadmap & Product** — PRD, roadmap, feature flags, feedback loops
10. **Meta / Docs Governance** — Docs registry, changelog, glossary, FAQ

---

## 🤝 Contributing

See **[DEVELOPMENT_SETUP.md](docs/onboarding/DEVELOPMENT_SETUP.md)** for:
- Code style (Kotlin convention, ktlint)
- Branch naming (`feature/`, `fix/`, `docs/`)
- Commit messages (conventional commits)
- Pull request process
- Code review checklist

## 📊 Project Status

### Current Status (October 2025)
- **Phase**: MVP Development (Phase 1)
- **Repository**: https://github.com/Farmeobaasje/talk2car
- **Build Status**: ⚠️ Java/Gradle compatibility issue (requires JDK downgrade or config fix)
- **Last Updated**: 2025-10-26
- **CI/CD**: GitHub Actions (fastlane + fullsuite) — *ready for setup*

### ✅ Completed
- Project structure initialized (automotive, mobile, shared modules)
- Documentation suite (architecture, safety, testing guides)
- ZenRules governance framework enabled
- Gradle configuration (compileSdkVersion fixed to 36)

### 🔴 Known Issues
| Issue | Severity | Status | Solution |
|-------|----------|--------|----------|
| Java version compatibility (class file 68) | Medium | Open | Use Java 21+ or configure gradle jvmargs |
| Tests not runnable locally | High | Open | Resolve Java/Gradle compatibility |
| CI/CD pipelines not configured | Medium | Open | Set up GitHub Actions workflows |

### 📋 Module Status
| Module | Status | Notes |
|--------|--------|-------|
| automotive | ✅ Structured | Ready for voice UI implementation |
| mobile | ✅ Structured | Companion app skeleton ready |
| shared/core | ✅ Configured | Core engine, ASR, LLM, TTS modules |
| shared/domain | ✅ Configured | Use cases (Conversation, AudioPipeline, SafetyCheck) |
| shared/data | ✅ Configured | API clients (Google Speech, OpenAI, TTS) |
| shared/common | ✅ Configured | Utilities, logging, constants |

### 🚀 Next Phase (Phase 1 Completion)
1. **Fix build environment** — Resolve Java/Gradle compatibility
2. **Run test suite** — Ensure all tests pass
3. **Implement voice input pipeline** — ASR + audio processing
4. **Set up CI/CD** — GitHub Actions workflows
5. **Configure API keys** — Google Cloud & OpenAI credentials

### 📞 Dev Setup
```bash
# Prerequisites
Android Studio Narwhal (2025.1+)
Android SDK 34+
Java JDK 21+ (recommended)
Kotlin 1.9+

# Quick build
./gradlew clean build

# Run tests (once build fixed)
./gradlew test
./gradlew lint
```

- **ZenCoder**: Enabled (see `.zencoder/phase-registry/`)

## 📞 Support & Escalation

- **Technical questions**: See [FAQ_TROUBLESHOOTING.md](docs/meta/FAQ_TROUBLESHOOTING.md)
- **Audio/voice issues**: See [RUNBOOK_AUDIO_ISSUES.md](docs/operations/RUNBOOK_AUDIO_ISSUES.md)
- **Build/crash issues**: See [RUNBOOK_CRASHES.md](docs/operations/RUNBOOK_CRASHES.md)
- **Performance**: See [RUNBOOK_LATENCY_SPIKES.md](docs/operations/RUNBOOK_LATENCY_SPIKES.md)

---

**Talk2Car** is developed under ZenRules v3.1 governance with automated phase tracking, CI enforcement, and structured handoff protocols. See `.zencoder/` for current phase status and roadmap.
