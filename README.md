# Aisle (grocery list)

Minimalist grocery list with store-aware views. UX prototype stage.

- Design: [DESIGN.md](DESIGN.md)
- Clickable prototype: [prototype/aisle.html](prototype/aisle.html) (page body for a Claude artifact; the artifact host adds the HTML head)
- Android app: [android/](android/) wraps the prototype in a simple app. The list is saved on the phone. Build on the mini PC with `cd android && ~/.local/bin/android-gradle :app:assembleDebug`; the app is then at `android/app/build/outputs/apk/debug/app-debug.apk`.
- On a computer: run `python3 web/serve.py` and the list opens in your browser at http://localhost:8765 (same page as the app, saved in that browser). To move it to the phone: ⋮ → Copy backup on the computer, then ⋮ → Restore from backup on the phone.
