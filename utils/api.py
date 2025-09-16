import requests
import base64
import os
from dotenv import load_dotenv
import logging

logging.basicConfig(
    level=logging.INFO,  # Nivel mínimo que se registrará
    format='%(asctime)s [%(levelname)s] %(message)s',  # Formato del mensaje
    filename='app.log',  # Archivo donde se guardan los logs
    filemode='a'  # 'a' para añadir, 'w' para sobrescribir
)

load_dotenv()


def connect_api():
    # Tu client_id y client_secret
    client_id = os.getenv("client_id")
    client_secret = os.getenv("client_secret")

    # Codificar credenciales en base64
    credentials = f"{client_id}:{client_secret}"
    encoded_credentials = base64.b64encode(credentials.encode()).decode()

    # Solicitud para obtener el token
    url = "https://accounts.spotify.com/api/token"
    headers = {
        "Authorization": f"Basic {encoded_credentials}",
        "Content-Type": "application/x-www-form-urlencoded"
    }
    data = {
        "grant_type": "client_credentials"
    }

    response = requests.post(url, headers=headers, data=data)
    token = response.json().get("access_token")

    return response