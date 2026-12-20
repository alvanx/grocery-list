#!/usr/bin/env python3
"""Run the grocery list on your home computer, and keep the phone app in sync with it.

    python3 web/serve.py              start it (opens the list in your browser)
    python3 web/serve.py --install    keep it running all the time, even after a restart (Linux)
    python3 web/serve.py --uninstall  undo --install

The computer keeps the master copy of the list in ~/.local/share/aisle/list.json.
Open the list in a browser at the address this prints. On the phone app: menu (⋮) →
Sync with home computer, and type the address it prints for the phone. The phone syncs
whenever it's on the same Wi-Fi, and works on its own copy when it isn't.

Anyone on your home Wi-Fi can open the list. Needs only Python 3, nothing to install.
"""
import datetime
import http.server
import json
import os
import pathlib
import shutil
import socket
import subprocess
import sys
import threading
import webbrowser

PORT = 8765
ROOT = pathlib.Path(__file__).resolve().parent.parent
HEAD = ROOT / "android/app/src/main/html/head.html"
BODY = ROOT / "prototype/aisle.html"
DATA = pathlib.Path(os.environ.get("AISLE_DATA") or pathlib.Path.home() / ".local/share/aisle")
LIST = DATA / "list.json"
BACKUPS = DATA / "backups"
MAX_BYTES = 5 * 1024 * 1024
lock = threading.Lock()


def page() -> bytes:
    # Built fresh on every load, so it always matches the latest prototype.
    head = HEAD.read_text(encoding="utf-8").replace(
        "</head>", "<script>window.AISLE_HOME = true;</script>\n</head>")
    return (head + BODY.read_text(encoding="utf-8") + "\n</body>\n</html>\n").encode("utf-8")


def read_list():
    try:
        return json.loads(LIST.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def backup_old():
    """Keep a copy of the list at most once an hour (the last 200), in case a sync goes wrong."""
    if not LIST.exists():
        return
    BACKUPS.mkdir(parents=True, exist_ok=True)
    olds = sorted(BACKUPS.glob("list-*.json"))
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H")
    if olds and olds[-1].name.startswith(f"list-{stamp}"):
        return
    shutil.copy2(LIST, BACKUPS / f"list-{stamp}{datetime.datetime.now():%M}.json")
    for old in olds[:-199]:
        old.unlink(missing_ok=True)


def save_list(new):
    """Keep the newest list. Returns the list the computer now holds."""
    with lock:
        cur = read_list()
        if cur and (cur.get("savedAt") or 0) > (new.get("savedAt") or 0):
            return cur  # the computer already has a newer change; the sender will take it
        DATA.mkdir(parents=True, exist_ok=True)
        backup_old()
        tmp = LIST.with_suffix(".tmp")
        tmp.write_text(json.dumps(new), encoding="utf-8")
        os.replace(tmp, LIST)
        return new


class Handler(http.server.BaseHTTPRequestHandler):
    def send(self, code, body: bytes, kind="application/json"):
        self.send_response(code)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path in ("/", "/index.html"):
            return self.send(200, page(), "text/html")
        if path == "/api/list":
            return self.send(200, json.dumps(read_list()).encode())
        self.send(404, b"null")

    def do_PUT(self):
        if self.path.split("?")[0] != "/api/list":
            return self.send(404, b"null")
        n = int(self.headers.get("Content-Length") or 0)
        if n <= 0 or n > MAX_BYTES:
            return self.send(413, b"null")
        try:
            new = json.loads(self.rfile.read(n))
            assert isinstance(new, dict) and isinstance(new.get("items"), list) and isinstance(new.get("cats"), list)
        except (ValueError, AssertionError):
            return self.send(400, b"null")
        self.send(200, json.dumps(save_list(new)).encode())

    def log_message(self, *args):
        pass  # keep the window quiet


def lan_address():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("10.255.255.255", 1))  # sends nothing; just picks the Wi-Fi/network address
            return s.getsockname()[0]
    except OSError:
        return None


SERVICE = pathlib.Path.home() / ".config/systemd/user/aisle.service"


def install():
    if not shutil.which("systemctl"):
        sys.exit("--install works on Linux only. Start it with: python3 web/serve.py")
    SERVICE.parent.mkdir(parents=True, exist_ok=True)
    SERVICE.write_text(f"""[Unit]
Description=Aisle grocery list
After=network-online.target

[Service]
ExecStart={sys.executable} {pathlib.Path(__file__).resolve()} --no-browser
Restart=always
RestartSec=5

[Install]
WantedBy=default.target
""")
    run = lambda *c: subprocess.run(c, capture_output=True, text=True)
    run("systemctl", "--user", "daemon-reload")
    r = run("systemctl", "--user", "enable", "--now", "aisle.service")
    if r.returncode:
        sys.exit("Couldn't start it:\n" + r.stderr)
    # Keep it running when nobody is logged in.
    r = run("loginctl", "enable-linger", os.environ.get("USER", ""))
    print("Installed. The list now runs all the time and starts again after a restart.")
    if r.returncode:
        print("Note: it may stop when you log out. To fix: sudo loginctl enable-linger $USER")
    show_addresses()


def uninstall():
    subprocess.run(["systemctl", "--user", "disable", "--now", "aisle.service"], capture_output=True)
    SERVICE.unlink(missing_ok=True)
    subprocess.run(["systemctl", "--user", "daemon-reload"], capture_output=True)
    print("Removed. Your list is still saved in", LIST)


def show_addresses():
    ip = lan_address()
    print(f"  On this computer:  http://localhost:{PORT}")
    if ip:
        print(f"  Other computers:   http://{ip}:{PORT}")
        print(f"  Phone app address: {ip}")


def main():
    args = sys.argv[1:]
    if "--install" in args:
        return install()
    if "--uninstall" in args:
        return uninstall()
    try:
        server = http.server.ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    except OSError:
        print(f"Port {PORT} is busy. Is the list already running? Open http://localhost:{PORT}")
        sys.exit(1)
    print("Grocery list is running (Ctrl+C to stop)")
    show_addresses()
    sys.stdout.flush()
    if "--no-browser" not in args:
        threading.Timer(0.5, lambda: webbrowser.open(f"http://localhost:{PORT}")).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
