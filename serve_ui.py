import http.server
import os
import socketserver

PORT = 8080
ROOT_DIR = os.path.join(os.path.dirname(__file__), "src", "View")

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT_DIR, **kwargs)

if __name__ == "__main__":
    print(f"Serving UI.html at http://localhost:{PORT}/UI.html")
    print("Press Ctrl+C to stop.")
    os.chdir(ROOT_DIR)
    with socketserver.TCPServer(("0.0.0.0", PORT), Handler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")
