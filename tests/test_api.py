import io
import json

from app.server import application


def run_request(path: str, method: str = 'GET', payload: dict | None = None):
    body = json.dumps(payload).encode('utf-8') if payload else b''
    captured = {}

    def start_response(status, headers):
        captured['status'] = status
        captured['headers'] = headers

    environ = {
        'REQUEST_METHOD': method,
        'PATH_INFO': path,
        'CONTENT_LENGTH': str(len(body)),
        'wsgi.input': io.BytesIO(body),
    }
    response_body = b''.join(application(environ, start_response))
    return captured['status'], dict(captured['headers']), response_body


def test_healthcheck() -> None:
    status, _, body = run_request('/health')

    assert status == '200 OK'
    assert json.loads(body)['status'] == 'ok'


def test_chat_endpoint() -> None:
    status, _, body = run_request(
        '/api/chat',
        method='POST',
        payload={
            'message': 'Our public API is timing out with elevated latency and 500s.',
            'customer_tier': 'business',
            'product_area': 'api',
        },
    )

    assert status == '200 OK'
    payload = json.loads(body)
    assert payload['matched_runbook'] == 'api-latency-spike'
    assert payload['severity'] == 'critical'
