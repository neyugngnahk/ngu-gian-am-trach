"""Serve the local build over loopback. No package installation or internet required."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.request import urlopen
import sys
import webbrowser

ROOT = Path(__file__).resolve().parents[1]
HOST = "127.0.0.1"

class Server(ThreadingHTTPServer):
    allow_reuse_address = False
    request_queue_size = 32

class Handler(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, ".js": "text/javascript",
                      ".glb": "model/gltf-binary", ".woff2": "font/woff2"}

    def list_directory(self, path):
        self.send_error(404)
        return None

    def send_head(self):
        full = Path(self.translate_path(self.path)).resolve()
        if ROOT not in full.parents or full.relative_to(ROOT).parts[0] not in {
            "game02", "exports", "storyboard", ".agents", "renders_characters", "renders_v2"
        }:
            self.send_error(404)
            return None
        return super().send_head()

    def log_message(self, *args):
        pass

def launch():
    for port in range(8766, 8785):
        url = f"http://{HOST}:{port}/game02/"
        try:
            server = Server((HOST, port), partial(Handler, directory=str(ROOT)))
        except OSError:
            try:
                with urlopen(url+"game.js",timeout=1) as response:
                    if response.read()==(ROOT/"game02"/"game.js").read_bytes():
                        print(url, flush=True)
                        if "--no-browser" not in sys.argv:
                            webbrowser.open(url)
                        return
            except OSError:
                pass
            continue
        with server:
            print(url, flush=True)
            print("Giu cua so nay trong khi choi. Ctrl+C de dong.",flush=True)
            if "--no-browser" not in sys.argv:
                webbrowser.open(url)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass
            return
    raise RuntimeError("No loopback port available")

if __name__=="__main__":
    launch()

