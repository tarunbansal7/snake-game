"""Minimal static file server that avoids http.server's CLI (which calls
os.getcwd() at import-time and fails inside sandboxed launchers)."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from http.server import SimpleHTTPRequestHandler
from socketserver import TCPServer

PORT = 8000
with TCPServer(("", PORT), SimpleHTTPRequestHandler) as httpd:
    httpd.serve_forever()
