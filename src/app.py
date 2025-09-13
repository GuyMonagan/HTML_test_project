from http.server import HTTPServer, BaseHTTPRequestHandler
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
        length = int(self.headers["Content-Length"])
        data = self.rfile.read(length).decode("utf-8")
        print("POST data:", data)  # выводим данные формы
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), SimpleHandler)
    print("Server running on http://localhost:8000")
    server.serve_forever()
