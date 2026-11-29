"""Start the course demo from an interactive Codespaces terminal."""
import os
from getpass import getpass
from wsgiref.simple_server import make_server

from app import app

PREDICTION_URL = (
    "https://azureluokittelijainstans-prediction.cognitiveservices.azure.com"
    "/customvision/v3.0/Prediction/90375de8-14f1-4bcc-8ecb-b1757076397c"
    "/classify/iterations/urheilulajit_v1/image"
)


def main():
    try:
        server = make_server("127.0.0.1", 8000, app)
    except OSError as error:
        raise SystemExit(f"Portin 8000 avaus epäonnistui. Pysäytä aiempi palvelin Ctrl+C:llä. {error}")
    with server:
        os.environ["PREDICTION_URL"] = PREDICTION_URL
        key = getpass("Liitä Azure Prediction -resurssin avain ja paina Enter: ").strip()
        if not key or any(char.isspace() for char in key):
            raise SystemExit("Liitä pelkkä avaimen arvo ja käynnistä demo uudelleen.")
        os.environ["PREDICTION_KEY"] = key
        os.environ["DEMO_USER"] = "miro"
        password = getpass("Valitse demolle salasana ja paina Enter: ")
        if not password:
            raise SystemExit("Anna demolle salasana.")
        os.environ["DEMO_PASSWORD"] = password
        print("Avaa Ports → 8000 → Open in Browser. Käyttäjä: miro", flush=True)
        print("http://127.0.0.1:8000", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()
