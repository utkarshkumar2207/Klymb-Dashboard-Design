import http.server
import os
import socketserver
from urllib.parse import urlparse

PORT = 8080
ROOT = os.path.dirname(os.path.abspath(__file__))

ROUTES = {
    "/": "Dashboard _ Klymb.ai.html",
    "/dashboard": "Dashboard _ Klymb.ai.html",
    "/dashboard/library": "Library _ Klymb.ai.html",
    "/learn/hackathon": "Hackathon _ Klymb.ai.html",
    "/learn/profile": "Your profile _ Klymb.ai.html",
    "/learn/system-design": "System Design course _ Klymb.ai.html",
}


class KlymbHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def do_GET(self):
        parsed = urlparse(self.path)
        clean_path = parsed.path.rstrip("/") or "/"
        if clean_path in ROUTES:
            self.path = "/" + ROUTES[clean_path].replace(" ", "%20")
        return super().do_GET()


if __name__ == "__main__":
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), KlymbHandler) as httpd:
        print(f"Serving Klymb AI locally at http://localhost:{PORT}")
        httpd.serve_forever()
