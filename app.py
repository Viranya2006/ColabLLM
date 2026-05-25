import os
import nest_asyncio
from pyngrok import ngrok

# SPEED OPTIMIZATIONS
os.environ["OLLAMA_FLASH_ATTENTION"] = "1"
os.environ["OLLAMA_CONTEXT_LENGTH"] = "4096"
os.environ["OLLAMA_NUM_PARALLEL"] = "1"
os.environ["OLLAMA_MAX_LOADED_MODELS"] = "1"
os.environ["OLLAMA_KEEP_ALIVE"] = "-1"

nest_asyncio.apply()

try:
    ngrok.kill()
except:
    pass

NGROK_TOKEN = os.getenv("NGROK_TOKEN")

ngrok.set_auth_token(NGROK_TOKEN)

http_tunnel = ngrok.connect(11434)

print("=" * 80)
print("🚀 OPENAI API ENDPOINT")
print(f"{http_tunnel.public_url}/v1")
print("=" * 80)

input("Press ENTER to stop server...\n")