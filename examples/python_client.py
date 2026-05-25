from openai import OpenAI

client = OpenAI(
    base_url="YOUR_NGROK_URL/v1",
    api_key="ollama"
)

response = client.chat.completions.create(
    model="qwen3.5:9b",
    messages=[
        {
            "role": "user",
            "content": "Write optimized Python API"
        }
    ]
)

print(response.choices[0].message.content)