"""Preview docs/ locally with live reload. Standard library only: python tools/serve.py [--port N] [--no-open]"""

import argparse
import functools
import http.server
import webbrowser
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"

# Added to HTML pages as they are served; the files on disk are never changed.
RELOAD = b"""<script>
(() => {
  let seen;
  addEventListener('beforeunload', () => sessionStorage.setItem('scroll', scrollY));
  addEventListener('load', () => setTimeout(() => scrollTo(0, +sessionStorage.getItem('scroll') || 0), 300));
  setInterval(async () => {
    try {
      const now = await (await fetch('/__changed', {cache: 'no-store'})).text();
      if (seen && now !== seen) location.reload();
      seen = now;
    } catch {}
  }, 700);
})();
</script>"""


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/__changed":
            stamp = max(f.stat().st_mtime_ns for f in DOCS.rglob("*") if f.is_file())
            return self.reply(str(stamp).encode(), "text/plain")
        file = Path(self.translate_path(path))
        if file.is_dir():
            file = file / "index.html"
        if file.suffix == ".html" and file.is_file():
            page = file.read_bytes()
            at = page.rfind(b"</body>")
            at = len(page) if at < 0 else at
            return self.reply(page[:at] + RELOAD + page[at:], "text/html; charset=utf-8")
        return super().do_GET()

    def reply(self, body, kind):
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *args):
        pass


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--no-open", action="store_true", help="do not open the browser")
    args = parser.parse_args()

    handler = functools.partial(Handler, directory=str(DOCS))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", args.port), handler)
    url = f"http://127.0.0.1:{args.port}/"
    print(f"Serving {DOCS} at {url} (Ctrl+C to stop)", flush=True)
    if not args.no_open:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
