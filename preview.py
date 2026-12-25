"""Local GitHub Pages preview. Only serve files inside docs/."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from urllib.parse import urlsplit

root = Path(__file__).resolve().parent
docs = root / 'docs'
prefix = json.loads((root / 'config.json').read_text(encoding="utf-8"))['projectPath']

class Preview(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(docs), **kwargs)

    def send_head(self):
        path = urlsplit(self.path).path
        if path in ('/', prefix.rstrip('/')) and path != prefix:
            self.send_response(302)
            self.send_header('Location', prefix)
            self.end_headers()
            return
        if not path.startswith(prefix):
            self.send_error(404)
            return
        self.path = '/' + self.path[len(prefix):]
        if not path.endswith('/') and Path(self.translate_path(self.path)).is_dir():
            self.send_response(301)
            self.send_header('Location', path + '/')
            self.end_headers()
            return
        return super().send_head()

    def list_directory(self, path):
        self.send_error(404)

    def send_error(self, code, message=None, explain=None):
        if code != 404:
            return super().send_error(code, message, explain)
        body = (docs / '404.html').read_bytes()
        self.send_response(404)
        self.send_header('Content-Type','text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        if self.command != 'HEAD':
            self.wfile.write(body)

if __name__ == '__main__':
    with ThreadingHTTPServer(('127.0.0.1', 8379), Preview) as server:
        print(f'http://127.0.0.1:8379{prefix}', flush=True)
        server.serve_forever()
