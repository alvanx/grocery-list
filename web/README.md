# Sync the list between your computer and phone

The mini PC keeps the master copy of the list. Any browser at home can open it, and the phone app syncs with it over home Wi-Fi.

## One-time setup

1. **On the mini PC**, from the project folder:
   ```
   git pull
   python3 web/serve.py --install
   ```
   It keeps running from then on, even after a restart. It prints two addresses: one for browsers, one for the phone app.
2. **Rebuild the phone app** (same as before): `cd android && ~/.local/bin/android-gradle :app:assembleDebug`, then install `android/app/build/outputs/apk/debug/app-debug.apk` over the old one.
3. **On the phone**, with the phone on home Wi-Fi: menu (⋮) → **Sync with home computer** → type the phone address → **Connect**. The computer's list replaces the phone's (there's Undo).

## Day to day

- **Fill the list on a computer:** open the browser address it printed (on the mini PC itself: http://localhost:8765).
- **At the store:** the phone works offline as usual. Check-offs sync back once you're home.
- **If both are changed while apart**, the most recent change wins for the whole list. The mini PC keeps hourly copies in `~/.local/share/aisle/backups/` just in case.

## If the phone can't connect

- Check the phone is on the same Wi-Fi as the mini PC.
- The mini PC's address can change after a router restart. Run `python3 web/serve.py --install` again to see the current one, and update it on the phone (menu → Change home computer address). Your router's settings can usually "reserve" an address so it never changes.
- A firewall on the mini PC may block it. On Ubuntu: `sudo ufw allow 8765/tcp`.

Anyone on your home Wi-Fi can open the list. To stop it running: `python3 web/serve.py --uninstall`.
