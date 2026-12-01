# Configurações da autenticação

# Estabelece se o licenciamento está ativo
REQUIRE_LICENSE = True

# Build ID
BUILD_ID = {{ build_id str }}

# Product Public Key
PUBLIC_KEY = {{ public_key str }}

# Auth Server URL
AUTH_SERVER_URL = {{ auth_server_url }}

# Arquivo de armazenamento do payload
PAYLOAD_FILE = "/data/client/payload.json"

# Arquivo de armazenamento do payload token
PAYLOAD_TOKEN = "/data/client/token.dat"
