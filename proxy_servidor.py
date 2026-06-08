#!/usr/bin/env python3
"""
Servidor Proxy HTTP Personalizado
Permite compartir conexión de internet desde el celular a través de la laptop
"""

import socket
import threading
import sys
from http.server import HTTPServer, SimpleHTTPRequestHandler
import requests
from urllib.parse import urlparse

class ProxyHTTPHandler(SimpleHTTPRequestHandler):
    """Manejador de solicitudes HTTP para proxy"""
    
    def do_GET(self):
        """Maneja solicitudes GET"""
        self.proxy_request()
    
    def do_POST(self):
        """Maneja solicitudes POST"""
        self.proxy_request()
    
    def do_HEAD(self):
        """Maneja solicitudes HEAD"""
        self.proxy_request()
    
    def do_PUT(self):
        """Maneja solicitudes PUT"""
        self.proxy_request()
    
    def do_DELETE(self):
        """Maneja solicitudes DELETE"""
        self.proxy_request()
    
    def proxy_request(self):
        """Procesa la solicitud como proxy"""
        try:
            # Si es localhost, servir archivos locales
            if "localhost" in self.headers.get("Host", "") or "127.0.0.1" in self.headers.get("Host", ""):
                super().do_GET()
                return
            
            # Si la URL es completa, usarla; si no, construirla
            url = self.path
            if not url.startswith('http'):
                url = f"http://{self.headers.get('Host', 'localhost')}{self.path}"
            
            print(f"[PROXY] {self.command} {url}")
            
            # Hacer la solicitud a través del proxy
            headers = dict(self.headers)
            headers.pop('Host', None)
            
            if self.command == 'GET':
                response = requests.get(url, headers=headers, timeout=10)
            elif self.command == 'POST':
                content_length = int(self.headers.get('Content-Length', 0))
                body = self.rfile.read(content_length) if content_length > 0 else None
                response = requests.post(url, data=body, headers=headers, timeout=10)
            else:
                response = requests.request(self.command, url, headers=headers, timeout=10)
            
            # Enviar respuesta al cliente
            self.send_response(response.status_code)
            for key, value in response.headers.items():
                self.send_header(key, value)
            self.end_headers()
            
            if response.content:
                self.wfile.write(response.content)
            
        except Exception as e:
            print(f"[ERROR] {str(e)}")
            self.send_error(500, f"Error de proxy: {str(e)}")
    
    def log_message(self, format, *args):
        """Personaliza los mensajes de log"""
        print(f"[{self.client_address[0]}] {format % args}")


def get_local_ip():
    """Obtiene la dirección IP local de la laptop"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"


def main():
    """Función principal para iniciar el servidor proxy"""
    puerto = 8080
    ip_local = get_local_ip()
    
    print("=" * 60)
    print("🚀 SERVIDOR PROXY HTTP PERSONALIZADO")
    print("=" * 60)
    print(f"✅ Escuchando en: http://{ip_local}:{puerto}")
    print(f"✅ También en: http://localhost:{puerto}")
    print("\n📱 Desde tu celular, usa:")
    print(f"   → http://{ip_local}:{puerto}")
    print("\n⚙️  Presiona CTRL+C para detener el servidor")
    print("=" * 60 + "\n")
    
    try:
        servidor = HTTPServer(('0.0.0.0', puerto), ProxyHTTPHandler)
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\n\n❌ Servidor detenido")
        sys.exit(0)
    except OSError as e:
        print(f"\n❌ Error: {e}")
        print(f"El puerto {puerto} podría estar en uso.")
        sys.exit(1)


if __name__ == "__main__":
    main()
