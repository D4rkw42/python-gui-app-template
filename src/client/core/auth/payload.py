# Módulo de manipulação de payload

from typing import TypedDict
from enum import Enum

import os
import json

from Crypto.Signature import pkcs1_15

from client.core.auth import PAYLOAD_FILE, PAYLOAD_TOKEN
from client.utils import GetPath

# Status de análise do Payload
class PayloadStatus(Enum):
    VALID = 0 # Payload válido e ativo
    EXPIRED = 1 # Payload válido e expirado
    INVALID = 2 # Payload inválido (corrompido ou adulterado)

# Representação do payload
class Payload(TypedDict):
    installID: str
    mode: str
    launchedAt: str
    expiresAt: str
    algorithm: str
    encoding: str

# Gerenciamento de payloads
class PayloadManager:
    # Lê o payload na memória
    @staticmethod
    def OpenPayload() -> Payload:
        payload_file = GetPath(PAYLOAD_FILE)

        if not os.path.exists(payload_file):
            raise RuntimeError("Payload file doesn't exist.")
        
        with open(payload_file, "r") as file:
            try:
                payload = json.loads(file.read())
            except:
                raise RuntimeError("Invalid JSON object.")

        return payload
    
    # Salva o payload na memória
    @staticmethod
    def SavePayload(payload: Payload):
        with open(GetPath(PAYLOAD_FILE), "w") as file:
            content = json.dumps(payload, indent=2)
            file.write(content)

    # Lê o payload token na memória
    @staticmethod
    def ReadPayloadToken() -> str:
        payload_token_file = GetPath(PAYLOAD_TOKEN)

        if not os.path.exists(payload_token_file):
            raise RuntimeError("There's no existing token.")

        with open(GetPath(PAYLOAD_TOKEN), "r") as file:
            return file.read()

    # Salva o payload token na memória
    @staticmethod
    def SavePayloadToken(token: str):
        with open(GetPath(PAYLOAD_TOKEN), "w") as file:
            file.write(token)

    # Verifica o status do payload
    @staticmethod
    def VerifyPayloadStatus(payload: Payload, token: str) -> PayloadStatus:
        return PayloadStatus.INVALID
