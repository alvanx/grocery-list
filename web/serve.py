#!/usr/bin/env python3
"""Run the grocery list on this computer, in your web browser.

    python3 web/serve.py

It shows the same page as the Android app (prototype/aisle.html) at
http://localhost:8765 and opens it in your browser. The list is saved in that
browser. Press Ctrl+C here to stop.

To move the list to your phone: menu (⋮) → Copy backup here, then on the phone
menu (⋮) → Restore from backup and paste.

Needs only Python 3, nothing to install. Always uses the same address, because
the browser keeps the list per address.
"""
import http.server
import pathlib
import sys
import threading
import webbrowser

PORT = 8765
ROOT = pathlib.Path(__file__).resolve().parent.parent
HEAD = ROOT / "android/app/src/main/html/head.html"
BODY = ROOT / "prototype/aisle.html"


def page() -> bytes:
    # Built fresh on every load, so it always matches the latest prototype.
    return (HEAD.read_text(encoding="utf-8") + BODY.read_text(encoding="utf-8")
            + "\n</body>\n</html>\n").encode("utf-8")


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?")[0] not in ("/", "/index.html"):
            self.send_error(404)
            return
        body = page()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass  # keep the window quiet


def main():
    try:
        server = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    except OSError:
        print(f"Port {PORT} is busy. Is the list already running? Open http://localhost:{PORT}")
        sys.exit(1)
    url = f"http://localhost:{PORT}"
    print(f"Grocery list is running at {url}  (Ctrl+C to stop)")
    threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
