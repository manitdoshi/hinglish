from http.server import BaseHTTPRequestHandler
import json, os, sys

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
BACKEND_DIR = os.path.join(BASE_DIR, 'backend')
sys.path.append(BACKEND_DIR)

from model import NormalizerModel
from preprocessing import Preprocessor

pre = Preprocessor(os.path.join(BACKEND_DIR, 'rules.yaml'))
nm = NormalizerModel(os.path.join(BACKEND_DIR, 'models'))

class handler(BaseHTTPRequestHandler):
    def _set_headers(self, status=200):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.send_header('Access-Control-Allow-Methods', 'OPTIONS, GET')
        self.end_headers()

    def do_OPTIONS(self):
        self._set_headers(200)

    def do_GET(self):
        self._set_headers(200)
        self.wfile.write(json.dumps({
            "status": "ok",
            "model_loaded": nm.loaded,
            "rules_loaded": True
        }).encode('utf-8'))