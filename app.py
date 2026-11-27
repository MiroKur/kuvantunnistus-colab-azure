"""Azure Custom Vision classifier. Start with gunicorn app:app."""
import base64
import hmac
import json
import os
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

MAX_BYTES = 4_000_000
PAGE = Path(__file__).with_name("index.html").read_bytes()


def app(env, start_response):
    def reply(status, value, headers=()):
        html = isinstance(value, bytes)
        body = value if html else json.dumps(value, ensure_ascii=False).encode()
        start_response(status, [("Content-Type", ("text/html" if html else "application/json") + "; charset=utf-8"),
                                ("Cache-Control", "no-store"), *headers])
        return [body]

    user = os.getenv("DEMO_USER")
    password = os.getenv("DEMO_PASSWORD")
    if not user or not password:
        return reply("503 Service Unavailable", {"error": "Demotunnus puuttuu palvelimen asetuksista."})
    token = base64.b64encode(f"{user}:{password}".encode())
    if not hmac.compare_digest(env.get("HTTP_AUTHORIZATION", "").encode(), b"Basic " + token):
        return reply("401 Unauthorized", {"error": "Kirjaudu sisään."},
                     [("WWW-Authenticate", 'Basic realm="Kuvantunnistus", charset="UTF-8"')])
    path = env["PATH_INFO"]
    if path == "/" and env["REQUEST_METHOD"] == "GET":
        return reply("200 OK", PAGE)
    if path != "/api/predict":
        return reply("404 Not Found", {"error": "Tuntematon osoite."})
    if env["REQUEST_METHOD"] != "POST":
        return reply("405 Method Not Allowed", {"error": "Käytä POST-metodia."}, [("Allow", "POST")])
    mime = env.get("CONTENT_TYPE", "")
    if mime not in ("image/jpeg", "image/png"):
        return reply("415 Unsupported Media Type", {"error": "Valitse JPEG- tai PNG-kuva."})
    try:
        size = int(env.get("CONTENT_LENGTH") or 0)
    except ValueError:
        size = 0
    if size > MAX_BYTES:
        return reply("413 Payload Too Large", {"error": "Kuvan enimmäiskoko on 4 Mt."})
    if size < 1:
        return reply("400 Bad Request", {"error": "Tyhjä tai puutteellinen lähetys."})
    data = env["wsgi.input"].read(size)
    signature = b"\xff\xd8\xff" if mime == "image/jpeg" else b"\x89PNG\r\n\x1a\n"
    if not data.startswith(signature) or len(data) != size:
        return reply("400 Bad Request", {"error": "Kuvatiedoston muoto ei täsmää."})
    url = os.getenv("PREDICTION_URL", "")
    key = os.getenv("PREDICTION_KEY")
    if not url.startswith("https://") or not key:
        return reply("503 Service Unavailable", {"error": "Prediction-asetukset puuttuvat."})
    request = Request(url, data=data, headers={"Prediction-Key": key, "Content-Type": "application/octet-stream"})
    try:
        with urlopen(request, timeout=15) as response:
            result = json.load(response)
        rows = sorted(result["predictions"], key=lambda row: row["probability"], reverse=True)
        if not rows:
            raise ValueError("empty result")
        return reply("200 OK", {"predictions": [{"class": row["tagName"], "probability": row["probability"]} for row in rows]})
    except HTTPError as error:
        return reply("502 Bad Gateway", {"error": f"Custom Vision palautti tilakoodin {error.code}."})
    except (URLError, TimeoutError, ValueError, KeyError, TypeError):
        return reply("502 Bad Gateway", {"error": "Luokittelupalvelun vastausta ei saatu."})


if __name__ == "__main__":
    from wsgiref.simple_server import make_server
    with make_server("127.0.0.1", 8000, app) as server:
        print("http://127.0.0.1:8000", flush=True)
        server.serve_forever()
