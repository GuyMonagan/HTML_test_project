import http.client
import threading
import time

import pytest

from src.app import server


@pytest.fixture(scope="module", autouse=True)
def start_server():
    # запускаем сервер в отдельном потоке
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    time.sleep(0.5)  # ждём полсекунды, пока сервер поднимется
    yield
    server.shutdown()


def test_get_index():
    conn = http.client.HTTPConnection("localhost", 8000)
    conn.request("GET", "/")
    response = conn.getresponse()
    body = response.read().decode("utf-8")

    assert response.status == 200
    assert '<h1 class="mb-4">Главная</h1>' in body


def test_get_catalog():
    conn = http.client.HTTPConnection("localhost", 8000)
    conn.request("GET", "/catalog.html")
    response = conn.getresponse()
    body = response.read().decode("utf-8")

    assert response.status == 200
    assert "<h1>Каталог</h1>" in body


def test_get_contacts():
    conn = http.client.HTTPConnection("localhost", 8000)
    conn.request("GET", "/contacts.html")
    response = conn.getresponse()
    body = response.read().decode("utf-8")

    assert response.status == 200
    assert "<title>Контакты</title>" in body
