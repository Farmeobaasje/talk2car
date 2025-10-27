# ⚡ QUICK START FOR DEVELOPERS (10 minutes)

Get Talk2Car running in 10 minutes. For detailed setup, see [DEVELOPMENT_SETUP.md](DEVELOPMENT_SETUP.md).

## 📋 Prerequisites

- ✅ Android Studio Narwhal (2025.1+)
- ✅ Automotive Emulator configured
- ✅ macOS / Linux / Windows with PowerShell
- ✅ JDK 17+ installed

## 🚀 Step 1: Clone & Setup

```bash
cd ~/projects  # or your desired location
git clone https://github.com/yourorg/Talk2Car.git
cd Talk2Car

# Install dependencies
./gradlew clean build
```

**Expected**: Build completes without errors (takes 2-3 min on first run).

---

## 🔑 Step 2: Add API Keys

Create `local.properties` in project root (already gitignored):

```properties
# local.properties
GOOGLE_CLOUD_SPEECH_API_KEY=your_google_speech_key_here
GOOGLE_CLOUD_TTS_API_KEY=your_google_tts_key_here
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4
ASR_LANGUAGE=en-US
TTS_LANGUAGE=en-US
```

### Where to get keys:
- **Google Speech API**: https://console.cloud.google.com/apis/library/speech.googleapis.com
- **Google TTS API**: https://console.cloud.google.com/apis/library/texttospeech.googleapis.com
- **OpenAI API**: https://platform.openai.com/api-keys

---

## 🚗 Step 3: Start Automotive Emulator

In Android Studio:
1. **Tools** → **AVD Manager**
2. Select **Automotive OS** emulator
3. Click **▶️ Start**
4. Wait for boot (~30 seconds)

Or command-line:
```bash
emulator -avd Automotive_OS_Emulator
```

---

## 📱 Step 4: Build & Deploy App

```bash
# Build automotive app
./gradlew :automotive:installDebug

# Launch activity
adb shell am start -n com.talk2car.automotive/.ui.MainActivity
```

**Expected**: App launches on emulator with splash screen → home screen.

---

## 🎤 Step 5: Test Voice Input

On emulator:
1. Tap **"Listen"** button
2. Say **"Ok Talk2Car, what's the weather?"**
3. Watch logs: `adb logcat | grep Talk2Car`
4. Expect: Text-to-speech response

---

## ✅ Verification Checklist

| Item | Status |
|------|--------|
| `./gradlew build` passes | ✅ or ❌ |
| Emulator boots | ✅ or ❌ |
| App installs without crash | ✅ or ❌ |
| Hotword detection works | ✅ or ❌ |
| Voice input → TTS output flows | ✅ or ❌ |

---

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| Build fails | Run `./gradlew clean build` or check Java version |
| Emulator won't boot | Check AVD config; allocate 2GB+ RAM in AVD settings |
| App crashes on launch | Check logcat: `adb logcat \| grep FATAL` |
| No voice output | Verify API keys in `local.properties` |
| Hotword not detecting | Check microphone permissions + volume |

See [FAQ_TROUBLESHOOTING.md](../meta/FAQ_TROUBLESHOOTING.md) for more.

---

## 📖 Next Steps

- ✅ **Read [ARCHITECTURE_OVERVIEW.md](../../architecture/ARCHITECTURE_OVERVIEW.md)** to understand how Talk2Car works
- ✅ **Read [DEVELOPMENT_SETUP.md](DEVELOPMENT_SETUP.md)** for detailed environment setup
- ✅ **Run tests**: `./gradlew test`
- ✅ **Check code**: Open `automotive/src/main/kotlin/com/talk2car/` in IDE

---

## 🔗 Quick Links

- **Architecture**: [ARCHITECTURE_OVERVIEW.md](../../architecture/ARCHITECTURE_OVERVIEW.md)
- **Full Setup**: [DEVELOPMENT_SETUP.md](DEVELOPMENT_SETUP.md)
- **Testing**: [TESTING_STRATEGY.md](../testing/TESTING_STRATEGY.md)
- **Troubleshooting**: [FAQ_TROUBLESHOOTING.md](../meta/FAQ_TROUBLESHOOTING.md)
- **Voice UI**: [VOICE_UI_GUIDELINES.md](../voice-ai/VOICE_UI_GUIDELINES.md)

**Got stuck?** Run:
```bash
./gradlew build --info  # Verbose logging
adb logcat | grep Talk2Car  # Watch app logs
```