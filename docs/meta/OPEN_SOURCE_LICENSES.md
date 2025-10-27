# Open Source Licenses

Component licenses and compliance.

## Direct Dependencies

### Android/Kotlin
- Android Framework: Apache 2.0
- Kotlin: Apache 2.0
- AndroidX: Apache 2.0

### Audio & Media
- ExoPlayer: Apache 2.0
- MediaCodec: Apache 2.0

### Networking
- OkHttp3: Apache 2.0
- Retrofit: Apache 2.0

### Storage
- Room: Apache 2.0
- DataStore: Apache 2.0

### Testing
- JUnit: EPL 1.0
- Mockito: MIT
- Espresso: Apache 2.0

### Logging
- Timber: Apache 2.0
- Crashlytics: Firebase (proprietary)

## Third-Party APIs
- Google Cloud Speech: Google TOS
- Google Cloud TTS: Google TOS
- OpenAI API: OpenAI TOS

## License Compliance

All dependencies verified:
- Apache 2.0: Permissive, commercial use OK
- MIT: Permissive, commercial use OK
- EPL: Permissive with conditions
- Proprietary: Vendor TOS apply

### License File

Place LICENSE file in project root containing:
1. List all dependencies
2. Copy of each license
3. Attribution notices

### No GPL or AGPL

Strict policy: No GPL/AGPL dependencies to avoid copyleft obligations.

## Compliance Checks

Run annually:
1. Audit new dependencies
2. Check license conflicts
3. Update LICENSE file
4. Legal review if needed

Tool: FOSS License Checker (fossology)
