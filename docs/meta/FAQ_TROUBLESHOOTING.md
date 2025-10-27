# FAQ and Troubleshooting

## Setup and Build

Q: Build fails with ANDROID_HOME error
A: Set ANDROID_HOME environment variable
   macOS: export ANDROID_HOME=~/Library/Android/sdk
   Linux: export ANDROID_HOME=~/Android/Sdk
   Windows: set ANDROID_HOME=C:\\Android\\Sdk

Q: Emulator won't boot
A: 1. Allocate 2GB+ RAM
   2. Enable virtualization in BIOS
   3. Use emulator -accel-check

## Audio and Voice

Q: No sound output
A: 1. Check device volume
   2. Verify TTS API key
   3. Check speaker permissions

Q: Hotword not detecting
A: 1. Check mic permission
   2. Speak clearly
   3. Verify ASR API key

Q: Speech too slow/fast
A: Edit local.properties
   TTS_SPEAKING_RATE=0.9 (slower)
   TTS_SPEAKING_RATE=1.1 (faster)

## Performance and Crashes

Q: App crashes on launch
A: Run: adb logcat | grep FATAL
   Check: 1. API keys present
          2. Emulator has RAM
          3. Clean: ./gradlew clean build

Q: High latency
A: 1. Check network
   2. Monitor API usage
   3. Profile with Android Profiler
