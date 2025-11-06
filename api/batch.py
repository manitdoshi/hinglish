from http.server import BaseHTTPRequestHandler
import json, os, sys

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
BACKEND_DIR = os.path.join(BASE_DIR, 'backend')
sys.path.append(BACKEND_DIR)

from preprocessing import Preprocessor
from model import NormalizerModel

pre = Preprocessor(os.path.join(BACKEND_DIR, 'rules.yaml'))
nm = NormalizerModel(os.path.join(BACKEND_DIR, 'models'))

class handler(BaseHTTPRequestHandler):
    def _set_headers(self, status=200):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.send_header('Access-Control-Allow-Methods', 'OPTIONS, POST')
        self.end_headers()

    def do_OPTIONS(self):
        self._set_headers(200)

    def do_POST(self):
        try:
            length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(length).decode('utf-8') if length else '{}'
            data = json.loads(body or '{}')
            texts = data.get('texts', [])
            items = []
            for t in texts:
                normalized, before, after, applied = pre.normalize(t)
                refined = nm.refine(normalized)
                items.append({
                    "input_text": t,
                    "result": {
                        "normalized": refined,
                        "tokens_before": before,
                        "tokens_after": after if refined == normalized else refined.split(),
                        "applied_rules": applied,
                        "model_used": "dl+rules" if nm.loaded else "rules"
                    }
                })
            self._set_headers(200)
            self.wfile.write(json.dumps({"items": items}).encode('utf-8'))
        except Exception as e:
            self._set_headers(500)
            self.wfile.write(json.dumps({"error": str(e)}).encode('utf-8'))