#!/usr/bin/env python3
"""
Simple HTTP server to serve the AI Assistant App demo
"""
import http.server
import socketserver
import os
import webbrowser

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.path = '/index_simple.html'
        return super().do_GET()

    def log_message(self, format, *args):
        # Suppress log messages for cleaner output
        pass

def run_server(port=8000):
    """Run the HTTP server"""
    os.chdir('C:\\Users\\USER\\Downloads\\ai-assistant-app')

    with socketserver.TCPServer(("", port), CustomHTTPRequestHandler) as httpd:
        print("🚀 AI Assistant App Demo Server")
        print("📱 Open your browser to: http://localhost:" + str(port))
        print("💡 This is a simplified version showing the app structure")
        print("🔧 Full AI features require dependency installation")
        print("⏹️  Press Ctrl+C to stop the server")
        print()

        # Auto-open browser
        try:
            webbrowser.open('http://localhost:' + str(port))
        except:
            pass

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n👋 Server stopped. Run again to restart.")

if __name__ == "__main__":
    run_server()</content>
<parameter name="filePath">C:\Users\USER\Downloads\ai-assistant-app\demo_server.py