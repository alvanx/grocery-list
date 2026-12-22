# Aisle (grocery list)

Minimalist grocery list with store-aware views. UX prototype stage.

- Design: [DESIGN.md](DESIGN.md)
- Next features spec (v0.4): [SPEC.md](SPEC.md)
- Clickable prototype: [prototype/aisle.html](prototype/aisle.html) (page body for a Claude artifact; the artifact host adds the HTML head)
- Shopping (sending lists to stores, prices, habits): [SHOPPING.md](SHOPPING.md)
- Android app: [android/](android/) wraps the prototype in a simple app. The list is saved on the phone. Build on the mini PC with `cd android && ~/.local/bin/android-gradle :app:assembleDebug`; the app is then at `android/app/build/outputs/apk/debug/app-debug.apk`.
- Sync between computer and phone (through the mini PC, over home Wi-Fi): see [web/README.md](web/README.md).
