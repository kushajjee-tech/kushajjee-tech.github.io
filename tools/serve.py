#!/usr/bin/env python3
"""Local preview server: python3 tools/serve.py [port]

Serves the repo like GitHub Pages does. The home page also links to sibling repositories that GitHub Pages
serves under the same domain (/TaskForDT/, /hireloop-prototype/, /mystic-trinity-retreat/). Those folders don't
exist in this repo, so locally they would 404. This server redirects them to the live site instead.
"""
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIVE = "https://kushajjee-tech.github.io"
SIBLINGS = ("/TaskForDT", "/hireloop-prototype", "/mystic-trinity-retreat")


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith(SIBLINGS) and not (ROOT / self.path.lstrip("/").split("?")[0]).exists():
            self.send_response(302)
            self.send_header("Location", LIVE + self.path)
            self.end_headers()
            return
        super().do_GET()


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    ThreadingHTTPServer(("", port), partial(Handler, directory=str(ROOT))).serve_forever()
