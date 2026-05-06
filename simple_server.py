import http.server
import socketserver
import os

os.chdir('C:\\Users\\USER\\Downloads\\ai-assistant-app')

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.path = '/index_simple.html'
        return super().do_GET()

print("Starting demo server...")
print("Open http://localhost:8000 in your browser")
print("Press Ctrl+C to stop")

with socketserver.TCPServer(("", 8000), Handler) as httpd:
    httpd.serve_forever()