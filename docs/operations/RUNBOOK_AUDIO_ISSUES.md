# Runbook: Audio Issues

Diagnosis and recovery for audio problems.

## No Sound Output

### Symptoms
- App runs but no voice output
- TTS generation completes but no audio plays

### Diagnosis
1. Check device volume: adb shell media volume
2. Check speaker status: adb shell dumpsys audio
3. Verify TTS API key in local.properties
4. Check ExoPlayer state: logcat | grep ExoPlayer

### Solutions
1. Verify TTS API key is valid
2. Test TTS endpoint manually:
   curl -X POST https://texttospeech.googleapis.com/v1/text:synthesize
3. Check audio permissions: Settings > App permissions > Microphone
4. Restart app: adb shell am force-stop com.talk2car.automotive
5. Restart emulator: emulator -avd Talk2Car_Automotive -no-cache

## No Microphone Input

### Symptoms
- App does not record audio
- Hotword detection fails
- ASR times out

### Diagnosis
1. Check mic permission: adb shell pm list permissions -d
2. Check mic recording: adb shell dumpsys audio
3. Verify ASR API key
4. Check audio buffer: logcat | grep AudioInputManager

### Solutions
1. Grant mic permission:
   adb shell pm grant com.talk2car.automotive android.permission.RECORD_AUDIO
2. Verify ASR API key is valid
3. Test ASR endpoint manually
4. Check emulator mic settings: AVD Manager > Edit > Microphone
5. Restart emulator with fresh audio: emulator -avd Talk2Car_Automotive -no-cache

## Audio Latency

### Symptoms
- Long delay between speech and response
- Response appears after 5+ seconds

### Diagnosis
1. Measure E2E latency: logcat | grep LATENCY
2. Profile individual components
3. Check network latency: ping api.openai.com
4. Monitor API quotas in Google Cloud Console

### Solutions
1. Reduce buffer size: AUDIO_BUFFER_SIZE_MS=50
2. Enable request caching for repeated queries
3. Check API quotas and upgrade if needed
4. Optimize prompt (fewer tokens)
5. Consider local LLM fallback

## Echo or Feedback

### Symptoms
- Hearing own voice echoed back
- Audio feedback loop

### Diagnosis
1. Check audio ducking: logcat | grep ducking
2. Verify speaker/mic isolation
3. Test with headphones

### Solutions
1. Enable audio ducking in AudioOutputManager
2. Reduce speaker volume
3. Use external microphone (emulator limitation)
4. Check ExoPlayer session ID settings
