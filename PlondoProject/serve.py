#!/usr/bin/env python3
"""
TimeClock Local Server
Serves the TimeClock app at http://localhost:8080
"""

import http.server
import socketserver
import os
import webbrowser
import threading

PORT = 8080
DIR = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR, **kwargs)

    def log_message(self, format, *args):
        # Clean log output
        print(f"  [{self.address_string()}] {format % args}")

def open_browser():
    import time
    time.sleep(0.5)
    webbrowser.open(f"http://localhost:{PORT}")

print("=" * 50)
print("  🕐 TIMECLOCK — Local Server")
print("=" * 50)
print(f"  Serving from: {DIR}")
print(f"  URL: http://localhost:{PORT}")
print(f"  Press Ctrl+C to stop")
print("=" * 50)

# Open browser automatically
threading.Thread(target=open_browser, daemon=True).start()

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    httpd.allow_reuse_address = True
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n  Server stopped.")
