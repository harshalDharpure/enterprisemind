"""Public guest-only search; no caller-controlled role or corpus."""
import json
from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlsplit
from search import search

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            query = parse_qs(urlsplit(self.path).query).get('q', [])
            if len(query) != 1:
                raise ValueError('Provide one query')
            result = {'results': search(query[0], 'guest'), 'scope': 'Fictional guest-visible documents only'}
            status = 200
        except ValueError as error:
            result = {'error': str(error)}
            status = 400
        body = json.dumps(result).encode()
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.end_headers()
        self.wfile.write(body)
