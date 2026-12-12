import json
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from search import search
from api.search import handler

class SearchTests(unittest.TestCase):
    def test_guest_cannot_retrieve_restricted_document(self):
        self.assertEqual(search('finance budget', 'guest'), [])
        self.assertEqual(search('finance budget', 'reviewer')[0]['id'], 'FIN-01')

    def test_visible_search_and_invalid_input(self):
        self.assertEqual(search('passwords', 'guest')[0]['id'], 'POL-02')
        for query in ('', 'x' * 201):
            with self.assertRaises(ValueError):
                search(query)
        with self.assertRaises(ValueError):
            search('policy', 'admin')

    def test_serverless_never_trusts_role_query(self):
        server = ThreadingHTTPServer(('127.0.0.1', 0), handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            url = f'http://127.0.0.1:{server.server_port}/api/search?q=finance&role=reviewer'
            with urllib.request.urlopen(url) as response:
                self.assertEqual(json.load(response)['results'], [])
        finally:
            server.shutdown()
            server.server_close()
            thread.join()

if __name__ == '__main__':
    unittest.main()
