# ðŸ› ï¸ DETAILED DEVELOPMENT SETUP

Complete environment configuration for Talk2Car development.

## ðŸ“‹ System Requirements

- OS: macOS 12+, Linux, or Windows 10/11
- RAM: 16 GB minimum (32 GB recommended)
- Storage: 50 GB free
- Java: JDK 21+

## 1ï¸âƒ£ Install JDK

macOS: rew install openjdk@21
Linux: sudo apt-get install openjdk-21-jdk
Windows: choco install openjdk21

## 2ï¸âƒ£ Install Android Studio

Download Narwhal (2025.1+) from https://developer.android.com/studio

## 3ï¸âƒ£ Configure SDK

Settings â†’ Languages & Frameworks â†’ Android SDK
- Android SDK Platform 34
- Build-Tools 34.0.0+
- Automotive OS system image (ARM64)

## 4ï¸âƒ£ Setup Project

`ash
git clone https://github.com/yourorg/Talk2Car.git
cd Talk2Car
./gradlew clean build
`

## 5ï¸âƒ£ Configure API Keys

Create local.properties:
`
GOOGLE_CLOUD_SPEECH_API_KEY=your_key
GOOGLE_CLOUD_TTS_API_KEY=your_key
OPENAI_API_KEY=your_key
`

## 6ï¸âƒ£ Create Emulator

`ash
avdmanager create avd -n "Talk2Car_Automotive" \
  -k "system-images;android-34;google_apis_playstore;arm64-v8a"
`

## 7ï¸âƒ£ Build & Run

`ash
./gradlew :automotive:installDebug
adb shell am start -n com.talk2car.automotive/.ui.MainActivity
`

See [QUICK_START_DEVELOPER.md](QUICK_START_DEVELOPER.md) for quick setup.
