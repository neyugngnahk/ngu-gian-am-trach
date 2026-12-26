"""Mở phòng duyệt cục bộ bằng Python tiêu chuẩn."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from pathlib import Path
import webbrowser
from urllib.request import urlopen
from urllib.error import URLError

root = Path(__file__).resolve().parents[1]
host, port = "127.0.0.1", 8765
url = f"http://{host}:{port}/storyboard/"
if __name__ == "__main__":
    try:
        with urlopen(url, timeout=1) as response:
            running = response.read() == (root / "storyboard" / "index.html").read_bytes()
    except (OSError, URLError):
        running = False
    if running:
        webbrowser.open(url)
    else:
        handler = partial(SimpleHTTPRequestHandler, directory=str(root))
        with ThreadingHTTPServer((host, port), handler) as server:
            print(url)
            webbrowser.open(url)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass
