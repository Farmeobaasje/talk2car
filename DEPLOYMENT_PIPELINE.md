# Deployment Pipeline

CI/CD flow for Talk2Car APK and updates.

## CI/CD Workflow

### GitHub Actions Pipelines

1. fastlane.yml (Quick checks - 5 min)
   - Run lint: ./gradlew lint
   - Run tests: ./gradlew test
   - Check APK budget: apk_budget_sentinel.py

2. fullsuite.yml (Full suite - 30 min)
   - Unit tests: ./gradlew test
   - Instrumented: ./gradlew connectedAndroidTest
   - Coverage report: ./gradlew testCoverage
   - Build APK: ./gradlew :automotive:bundleRelease
   - Size analysis: apk_budget_sentinel.py

## Build Artifacts

### APK Generation
1. Build signed APK:
   ./gradlew :automotive:bundleRelease

2. Generate APK for distribution:
   bundletool build-apks --bundle=automotive-release.aab

3. Artifacts stored in build/outputs/

### APK Budget

Max sizes:
- APK: 100 MB
- Method count: 80k methods
- Dex files: 2 dex files max

Sentinel checks on every build.

## Testing Before Deployment

1. Unit tests pass: 80%+ coverage
2. Instrumented tests pass on Automotive emulator
3. Manual QA: Voice scenarios tested
4. Security: No hardcoded secrets
5. Performance: Latency under target

## Release Process

1. Code review and merge to main
2. Tag release: v1.0.0
3. CI runs full suite
4. Manual testing on real device
5. Upload to Google Play Console
6. Internal testing track
7. Gradual rollout (10%, 25%, 50%, 100%)

## Monitoring Post-Deployment

1. Crashlytics dashboard
2. Performance metrics
3. User feedback
4. Latency monitoring
5. Error rate tracking

If issues detected:
- Pause rollout
- Investigate
- Hotfix or rollback
- Re-deploy
