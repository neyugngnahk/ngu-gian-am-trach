"""Read-only loopback preview of the lookdev03 overlay."""
import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import mimetypes
from pathlib import Path
import ntpath
import shutil
from urllib.parse import unquote
import webbrowser

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ALLOWED = {"game02", "exports", "storyboard", ".agents", "renders_characters", "renders_v2"}
ADDRESS = ("127.0.0.1", 8773)
URL = "http://127.0.0.1:8773/game02/"
MIME = {".js": "text/javascript", ".mjs": "text/javascript",
        ".glb": "model/gltf-binary", ".woff2": "font/woff2"}

try:
    reserved = ntpath.isreserved
except AttributeError:  # Python < 3.13
    from pathlib import PureWindowsPath
    def reserved(name):
        return PureWindowsPath(name).is_reserved()


def locate(target):
    path = unquote(target.split("?", 1)[0], errors="strict")
    if not path.startswith("/") or "\\" in path or ":" in path:
        return None
    if path.endswith("/"):
        path += "index.html"
    top, *parts = path[1:].split("/")
    if top not in ALLOWED or not parts:
        return None
    for part in parts:
        if (not part or part.endswith((" ", ".")) or reserved(part)
                or any(ord(c) < 32 for c in part)):
            return None
    bases = [ROOT / top]
    if top == "game02":
        bases.insert(0, HERE / "override")
    for base in bases:
        candidate = base.joinpath(*parts).resolve()
        if base not in candidate.parents:
            return None
        if candidate.is_file():
            return candidate
    return None


class Preview(BaseHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self):
        try:
            file = locate(self.path)
            if file is None:
                return self.send_error(404)
            stream = file.open("rb")
        except (ValueError, RuntimeError, OSError):
            return self.send_error(404)
        with stream:
            size = stream.seek(0, 2)
            stream.seek(0)
            self.send_response(200)
            mime = MIME.get(file.suffix.lower()) or mimetypes.guess_type(str(file))[0]
            self.send_header("Content-Type", mime or "application/octet-stream")
            self.send_header("Content-Length", str(size))
            self.end_headers()
            if self.command == "GET":
                shutil.copyfileobj(stream, self.wfile)

    do_HEAD = do_GET


class Server(ThreadingHTTPServer):
    allow_reuse_address = False
    request_queue_size = 32


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()
    try:
        server = Server(ADDRESS, Preview)
    except OSError as exc:
        parser.error(f"Cannot bind 127.0.0.1:8773. {exc}")
    with server:
        print(URL, "  Ctrl+C to stop", flush=True)
        if not args.no_browser:
            webbrowser.open(URL)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
