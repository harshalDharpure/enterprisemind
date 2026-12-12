"""Local standalone server for the fictional search demo."""
from http.server import ThreadingHTTPServer
from pathlib import Path
from api.search import handler as SearchHandler

class Handler(SearchHandler):
    def do_GET(self):
        if self.path == '/':
            body = Path(__file__).with_name('index.html').read_bytes()
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path.startswith('/api/search?'):
            super().do_GET()
        else:
            self.send_error(404)

if __name__ == '__main__':
    print('EnterpriseMind local demo: http://127.0.0.1:8004', flush=True)
    ThreadingHTTPServer(('127.0.0.1', 8004), Handler).serve_forever()
