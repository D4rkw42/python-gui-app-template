# Função para caminho relativo na aplicação

import os

# Retorna o caminho absoluto a partir do caminho relativo
def GetPath(relative_path: str) -> str:
    return os.getcwd() + relative_path
