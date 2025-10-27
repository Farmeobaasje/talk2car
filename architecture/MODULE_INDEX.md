
# MODULE_INDEX — ParkView
| Module | Verantwoordelijkheid | Kernbestanden | Afhankelijkheden |
|---|---|---|---|
| app | Car entrypoint | MainCarAppService.kt | policy, media, ui |
| ui | Composables | ParkedVideoScreen.kt, AudioFallbackScreen.kt | media, policy |
| media | Media3 | PlaybackController.kt, Media3SessionManager.kt | policy |
| policy | UX gating | DrivingStatePolicy.kt, UXRestrictionsManager.kt | Car App Library |
| qr | Pairing | QRLinkManager.kt, PairingHandler.kt | storage |
| storage | Opslag | UserPreferences.kt, VideoCacheStore.kt | - |
