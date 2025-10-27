# Performance Profiling

Logging and trace tools for performance analysis.

## Android Profiler

### CPU Profiling
1. Open Android Profiler: View > Tool Windows > Profiler
2. Record for 30 seconds during voice interaction
3. Identify hot functions
4. Look for main thread blocking

Expected hot spots:
- AudioProcessor (audio format conversion)
- LLM network request
- TTS MP3 generation

### Memory Profiling
1. Record memory allocations
2. Dump Java heap
3. Analyze object retention

Target:
- Heap size: < 100 MB
- No GC pauses > 50ms
- No memory leaks

### Network Profiling
1. Monitor API requests
2. Check payload sizes
3. Verify compression

Target:
- Request size: < 50 KB
- Response size: < 200 KB
- No retransmissions

## Perfetto Tracing

System-wide performance analysis:

1. Connect device: adb devices
2. Start trace:
   adb shell perfetto --config perfetto-config.txt -o /data/trace.pb

3. Pull trace: adb pull /data/trace.pb
4. Open in ui.perfetto.dev
5. Analyze frames, threads, events

## Logcat Filtering

Extract performance logs:
adb logcat | grep LATENCY
adb logcat | grep PERF
adb logcat | grep ANR

## Benchmarking

Custom benchmarks in tests:
benchmark {
    measureBlock {
        // Code to measure
    }
}

Compare across builds.

## Production Monitoring

Via Firebase Performance:
- Automatic screen tracing
- Custom trace markers
- Network request tracking
- Alert on degradation
