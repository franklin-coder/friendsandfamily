#!/usr/bin/env python3
"""
Simple HTTP Server for Friends & Family Bake Landing Page
Servidor HTTP Simple para la Landing Page de Friends & Family Bake

Usage / Uso:
    python3 server.py

Then open your browser at / Luego abre tu navegador en:
    http://localhost:8000
"""

import http.server
import socketserver
import os
import sys

# Configuration / Configuración
PORT = 8888
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)
    
    def end_headers(self):
        # Add CORS headers for local development
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        super().end_headers()
    
    def log_message(self, format, *args):
        # Custom logging with emojis
        print(f"🥐 {self.address_string()} - {format % args}")

def main():
    print("=" * 70)
    print("🥖 Friends & Family Bake - Portfolio Landing Page Server")
    print("=" * 70)
    print(f"\n📂 Serving directory: {DIRECTORY}")
    print(f"🌐 Server running at: http://localhost:{PORT}")
    print(f"📱 Local network: http://{get_local_ip()}:{PORT}")
    print("\n🛑 Press Ctrl+C to stop the server\n")
    print("=" * 70)
    
    # Change to the directory containing this script
    os.chdir(DIRECTORY)
    
    # Create and start server
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n🛑 Server stopped by user")
            print("👋 Goodbye! / ¡Adiós!")
            sys.exit(0)

def get_local_ip():
    """Get local IP address"""
    import socket
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

if __name__ == "__main__":
    main()
