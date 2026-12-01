# Funções executadas ao iniciar o aplicativo

import os

from client.settings import *
from client.globals import *

from client.core import Manifest, manifest
from client.utils import GetPath

# Função de setup inicial
def Setup():
    # Cria diretórios essenciais
    CreateDirectories()

    # Carrega o Manifest na memória
    Manifest.Load(manifest)

# Cria os diretórios essenciais para o funcionamento do aplicativo
def CreateDirectories():
    for dir in APPLICATION_DIRS:
        os.makedirs(GetPath(dir), exist_ok=True)
