# API Documentation

## Overview

The Video Generation API provides REST endpoints for generating videos from topics using a completely free, open-source pipeline.

**Base URL:** `http://localhost:8000`

**Documentation:** `http://localhost:8000/docs` (Swagger UI)

## Authentication

Currently, no authentication is required. For production, add authentication headers as needed.

## Endpoints

### 1. Health Check

Check API and system status.

**Endpoint:**
```
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "ollama_connected": true,
  "tts_ready": true,
  "message": "API is operational"
}
```

**Status Values:**
- `healthy` - All systems operational
- `degraded` - API running but Ollama not connected
- `error` - System error

### 2. Generate Script

Generate a structured video script from a topic.

**Endpoint:**
```
POST /generate-script
```

**Request Body:**
```json
{
  "topic": "Why Money Systems Fail",
  "duration": 180,
  "template": "analytical",
  "num_segments": 5
}
```

**Parameters:**
| Parameter | Type | Default | Range | Description |
|-----------|------|---------|-------|-------------|
| topic | string | - | 5-200 chars | Video topic |
| duration | integer | 180 | 30-600 | Target duration in seconds |
| template | string | "analytical" | analytical, casual, educational | Script style |
| num_segments | integer | 5 | 3-10 | Number of script segments |

**Response:**
```json
{
  "success": true,
  "topic": "Why Money Systems Fail",
  "title": "Understanding Why Money Systems Fail",
  "description": "An analytical exploration of: Why Money Systems Fail...",
  "total_duration": 182.5,
  "segments": [
    {
      "index": 0,
      "text": "Did you know that most money systems...",
      "duration": 35.2,
      "type": "hook",
      "emphasis_text": ["Money systems", "Infinite growth"],
      "tags": ["money", "system"]
    }
  ],
  "script_text": "[HOOK] Did you know..."
}
```

**Example:**
```bash
curl -X POST http://localhost:8000/generate-script \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "Understanding Bitcoin",
    "duration": 180,
    "template": "educational",
    "num_segments": 5
  }'
```

### 3. Generate Full Video

Start background video generation.

**Endpoint:**
```
POST /generate-video
```

**Request Body:** (same as /generate-script)

**Response:**
```json
{
  "session_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "processing",
  "message": "Video generation started"
}
```

**Example:**
```bash
curl -X POST http://localhost:8000/generate-video \
  -H "Content-Type: application/json" \
  -d '{"topic": "Bitcoin: Digital Currency", "duration": 180}'

# Response
{
  "session_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "processing"
}
```

### 4. Get Generation Status

Check status of a video generation session.

**Endpoint:**
```
GET /status/{session_id}
```

**Response:**
```json
{
  "status": "completed",
  "topic": "Bitcoin: Digital Currency",
  "progress": 100,
  "output": "/tmp/vidgen/output/20240115_120000/final_with_effects.mp4",
  "error": null
}
```

**Status Values:**
- `processing` - Currently generating
- `completed` - Successfully generated
- `failed` - Generation failed

**Example:**
```bash
curl http://localhost:8000/status/550e8400-e29b-41d4-a716-446655440000
```

## Response Formats

### Success Response

All successful responses include:
```json
{
  "success": true,
  "data": { /* endpoint-specific data */ }
}
```

### Error Response

Error responses include:
```json
{
  "detail": "Error description"
}
```

With HTTP status codes:
- `200` - Success
- `400` - Bad request (validation error)
- `404` - Not found (session not found)
- `500` - Server error
- `503` - Service unavailable (Ollama not running)

## Rate Limiting

Currently no rate limiting. For production, implement based on your needs.

## Timeouts

- Script generation: 5 minutes
- Full video generation: 1 hour
- API call: 5 seconds (script), 10 seconds (video), 300 seconds (video generation)

## Examples

### Python Client

```python
from src.api.client import VideoGenClient

client = VideoGenClient("http://localhost:8000")

# Generate script
script = client.generate_script(
    topic="AI and Jobs",
    duration=180,
    template="casual"
)
print(f"Generated {len(script['segments'])} segments")

# Generate full video
video = client.generate_video(
    topic="Climate Change",
    wait=True  # Wait for completion
)
print(f"Video saved: {video['output']}")

client.close()
```

### JavaScript/Node.js

```javascript
const baseURL = "http://localhost:8000";

// Generate script
async function generateScript(topic) {
  const response = await fetch(`${baseURL}/generate-script`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      topic: topic,
      duration: 180,
      template: "analytical"
    })
  });
  return await response.json();
}

// Check status
async function checkStatus(sessionId) {
  const response = await fetch(`${baseURL}/status/${sessionId}`);
  return await response.json();
}

// Usage
const script = await generateScript("Bitcoin Explained");
console.log(script);
```

### cURL Examples

```bash
# Generate script
curl -X POST http://localhost:8000/generate-script \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "Quantum Computing",
    "duration": 180,
    "template": "educational",
    "num_segments": 5
  }' | jq .

# Generate video
curl -X POST http://localhost:8000/generate-video \
  -H "Content-Type: application/json" \
  -d '{"topic": "Space Exploration"}' | jq .

# Check status
curl http://localhost:8000/status/550e8400-e29b-41d4-a716-446655440000 | jq .

# Health check
curl http://localhost:8000/health | jq .
```

## WebSocket Support (Future)

Planned for real-time progress updates:

```javascript
const ws = new WebSocket("ws://localhost:8000/ws/status/session-id");
ws.onmessage = (event) => {
  const data = JSON.parse(event.data);
  console.log(`Progress: ${data.progress}%`);
};
```

## Webhooks (Future)

Planned for async notifications:

```json
{
  "webhook_url": "https://yourserver.com/callback",
  "events": ["video.generated", "video.failed"]
}
```

## API Versioning

Current version: **v1** (URL: `/v1/...`)

Planned for future versions:
- v2: WebSocket support
- v3: Batch processing

## Limitations

- Single video generation per session
- No concurrent generations (by design)
- No authentication (use reverse proxy for security)
- File size limited by disk space

## Best Practices

1. **Check health before starting:**
   ```bash
   curl http://localhost:8000/health
   ```

2. **Use meaningful topics (5-200 chars):**
   ```json
   { "topic": "Why sleep is essential for brain health" }
   ```

3. **Poll status with backoff:**
   ```python
   import time
   wait = 5
   while True:
       status = client.get_status(session_id)
       if status['status'] != 'processing':
           break
       time.sleep(wait)
       wait = min(wait * 1.5, 30)  # Max 30 seconds
   ```

4. **Handle errors gracefully:**
   ```python
   try:
       result = client.generate_script(topic)
   except requests.RequestException as e:
       print(f"API error: {e}")
   ```

## Performance Metrics

| Operation | CPU | Time |
|-----------|-----|------|
| Health check | Minimal | <100ms |
| Generate script | Moderate | 30-60s |
| Generate video | High | 5-15min |

## Support

- **Bugs**: GitHub Issues
- **Questions**: GitHub Discussions
- **Docs**: [README.md](../README.md)

---

**API Documentation v1.0**
