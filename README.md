# ColabLLM

Run modern LLMs completely FREE using Google Colab + Ollama + ngrok.

Expose models like Qwen3.5 as an OpenAI-compatible REST API endpoint.

---

## Features

- FREE LLM hosting on Google Colab
- OpenAI-compatible REST API
- Optimized for T4 GPU
- Ollama backend
- ngrok public endpoint
- Fast Qwen3.5 support
- Flash Attention enabled

---

## Supported Models

- qwen3.5:9b
- qwen3-coder
- deepseek-r1
- mistral-small3

---

## Quick Start

### Install Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### Pull Model

```bash
ollama pull qwen3.5:9b
```

### Start Ollama

```bash
ollama serve
```

### Run API Tunnel

```bash
python app.py
```

---

## API Endpoint

```bash
https://xxxxx.ngrok-free.app/v1
```

---

## OpenAI Compatible Example

```python
from openai import OpenAI

client = OpenAI(
    base_url="YOUR_NGROK_URL/v1",
    api_key="ollama"
)

response = client.chat.completions.create(
    model="qwen3.5:9b",
    messages=[
        {"role": "user", "content": "Write FastAPI server"}
    ]
)

print(response.choices[0].message.content)
```

---

## Optimized for T4

Recommended settings:

- Context Length: 4096
- Flash Attention: ON
- Quantized Models
- Single parallel request

---

## License

MIT