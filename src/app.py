from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"


class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Если запрошен корень "/", то открываем index.html
        if self.path in ["/", "/index.html"]:
            file_path = TEMPLATES_DIR / "index.html"
        else:
            # Убираем первый слэш и ищем файл в templates
            file_path = TEMPLATES_DIR / self.path.lstrip("/")

        try:
            with open(file_path, encoding="utf-8") as f:
                self.send_response(200)
                self.send_header("Content-type", "text/html; charset=utf-8")
                self.end_headers()
                self.wfile.write(f.read().encode("utf-8"))
        except FileNotFoundError:
            self.send_error(404, "File Not Found")

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        data = self.rfile.read(length).decode("utf-8") if length > 0 else ""
        print("POST data:", data)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")


# 👇 теперь сервер доступен при импорте (для тестов)
server = HTTPServer(("localhost", 8000), SimpleHandler)


if __name__ == "__main__":
    print("Server running on http://localhost:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        server.server_close()
