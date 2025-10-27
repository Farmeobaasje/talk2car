
# app_module — ParkView
- MainCarAppService: kiest Screen obv UXRestrictions (parked vs driving)
- AppScreenManager: beheert ScreenType/PlaybackState; StateFlow naar UI
- AppLifecycleObserver: synchroniseert lifecycle met Playback/Policy
Tests: mock CarContext/Policy; verify schermselectie en transities.
