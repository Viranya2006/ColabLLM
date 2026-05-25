# API Documentation

## Chat Completion

POST `/v1/chat/completions`

### Example

```json
{
  "model": "qwen3.5:9b",
  "messages": [
    {
      "role": "user",
      "content": "Hello"
    }
  ]
}
```