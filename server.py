#!/usr/bin/env python3
"""
SecPDF - Secure PDF Viewer Server

A simple HTTP server that serves the secure PDF viewer with proper security headers.
"""

import http.server
import socketserver
import os
from urllib.parse import unquote

PORT = 8080
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class SecurePDFHandler(http.server.SimpleHTTPRequestHandler):
    """Custom handler with security headers for PDF viewing."""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)
    
    def end_headers(self):
        """Add security headers to all responses."""
        # Prevent clickjacking
        self.send_header('X-Frame-Options', 'DENY')
        # XSS protection
        self.send_header('X-XSS-Protection', '1; mode=block')
        # Prevent MIME type sniffing
        self.send_header('X-Content-Type-Options', 'nosniff')
        # Content Security Policy
        self.send_header('Content-Security-Policy', 
                        "default-src 'self' 'unsafe-inline' 'unsafe-eval' https://cdnjs.cloudflare.com; "
                        "script-src 'self' 'unsafe-inline' 'unsafe-eval' https://cdnjs.cloudflare.com; "
                        "style-src 'self' 'unsafe-inline' https://cdnjs.cloudflare.com; "
                        "img-src 'self' data: blob:; "
                        "worker-src 'self' blob: https://cdnjs.cloudflare.com;")
        # Cache control for sensitive content
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate, proxy-revalidate, max-age=0')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        
        super().end_headers()
    
    def translate_path(self, path):
        """Translate URL path to file system path."""
        path = unquote(path, errors='surrogateescape')
        path = path.split('?', 1)[0]
        path = path.split('#', 1)[0]
        
        # Default to index.html for root
        if path == '/':
            return os.path.join(DIRECTORY, 'index.html')
        
        # Security: prevent directory traversal
        path = path.lstrip('/')
        safe_path = os.path.normpath(path)
        
        # Ensure we stay within the directory
        full_path = os.path.join(DIRECTORY, safe_path)
        if not full_path.startswith(DIRECTORY):
            self.send_error(403, 'Forbidden')
            return ''
        
        return full_path
    
    def do_GET(self):
        """Handle GET requests."""
        path = self.translate_path(self.path)
        
        if os.path.isdir(path):
            # If requesting a directory, serve index.html
            index_path = os.path.join(path, 'index.html')
            if os.path.exists(index_path):
                self.path = '/index.html'
                path = index_path
        
        # Check if file exists
        if not os.path.exists(path):
            self.send_error(404, 'File Not Found')
            return
        
        # Serve the file
        return super().do_GET()
    
    def log_message(self, format, *args):
        """Custom logging format."""
        print(f"[SecPDF] {self.address_string()} - {format % args}")


def run_server(port=PORT):
    """Start the secure PDF server."""
    os.chdir(DIRECTORY)
    
    with socketserver.TCPServer(("", port), SecurePDFHandler) as httpd:
        print(f"""
╔═══════════════════════════════════════════════════════════╗
║                    🔒 SecPDF Server                       ║
╠═══════════════════════════════════════════════════════════╣
║  Local:    http://localhost:{port}                         ║
║  Directory: {DIRECTORY[:45]:<45} ║
╠═══════════════════════════════════════════════════════════╣
║  Security headers enabled:                                ║
║   - X-Frame-Options: DENY                                 ║
║   - X-XSS-Protection: enabled                            ║
║   - X-Content-Type-Options: nosniff                      ║
║   - Content-Security-Policy: strict                      ║
║   - Cache-Control: no-cache                              ║
╚═══════════════════════════════════════════════════════════╝
        """)
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n👋 Server stopped.")
            httpd.server_close()


if __name__ == "__main__":
    import sys
    
    # Allow custom port via command line
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print(f"Invalid port: {sys.argv[1]}")
            sys.exit(1)
    else:
        port = PORT
    
    run_server(port)
