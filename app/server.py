import json
from pathlib import Path
from wsgiref.simple_server import make_server

from app.config import settings
from app.models import ChatRequest
from app.services.assistant import SupportEngineerAssistant

assistant = SupportEngineerAssistant()
BASE_DIR = Path(__file__).resolve().parent


def _json(start_response, status: str, payload: dict) -> list[bytes]:
    body = json.dumps(payload).encode("utf-8")
    start_response(status, [("Content-Type", "application/json"), ("Content-Length", str(len(body)))])
    return [body]


def _html(start_response, html: str) -> list[bytes]:
    body = html.encode("utf-8")
    start_response("200 OK", [("Content-Type", "text/html; charset=utf-8"), ("Content-Length", str(len(body)))])
    return [body]


def _text(start_response, status: str, text: str, content_type: str) -> list[bytes]:
    body = text.encode("utf-8")
    start_response(status, [("Content-Type", content_type), ("Content-Length", str(len(body)))])
    return [body]


def application(environ, start_response):
    method = environ["REQUEST_METHOD"]
    path = environ.get("PATH_INFO", "/")

    if path == "/health" and method == "GET":
        return _json(start_response, "200 OK", {"status": "ok", "environment": settings.environment})

    if path == "/api/chat" and method == "POST":
        try:
            size = int(environ.get("CONTENT_LENGTH") or 0)
            raw = environ["wsgi.input"].read(size)
            payload = json.loads(raw.decode("utf-8"))
            request = ChatRequest(
                message=payload["message"],
                customer_tier=payload.get("customer_tier", "standard"),
                product_area=payload.get("product_area") or None,
            )
            if len(request.message.strip()) < 5:
                raise ValueError("message must be at least 5 characters")
        except (KeyError, ValueError, json.JSONDecodeError) as exc:
            return _json(start_response, "400 Bad Request", {"error": str(exc)})

        response = assistant.respond(request)
        return _json(start_response, "200 OK", response.to_dict())

    if path == "/" and method == "GET":
        html = (BASE_DIR / "templates" / "index.html").read_text(encoding="utf-8")
        html = html.replace("{{ app_name }}", settings.app_name)
        return _html(start_response, html)

    if path == "/static/styles.css" and method == "GET":
        return _text(start_response, "200 OK", (BASE_DIR / "static" / "styles.css").read_text(encoding="utf-8"), "text/css")

    if path == "/static/app.js" and method == "GET":
        return _text(start_response, "200 OK", (BASE_DIR / "static" / "app.js").read_text(encoding="utf-8"), "application/javascript")

    return _json(start_response, "404 Not Found", {"error": "not found"})


if __name__ == "__main__":
    with make_server("0.0.0.0", 8000, application) as server:
        print("AI Support Engineer Assistant running on http://127.0.0.1:8000")
        server.serve_forever()
