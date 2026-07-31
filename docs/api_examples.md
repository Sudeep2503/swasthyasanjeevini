# API examples

## Authentication

### Login
Request:
```json
{
  "email": "user@example.com",
  "password": "secret123"
}
```

Response:
```json
{
  "success": true,
  "message": "Login successful",
  "data": {
    "access_token": "<token>",
    "refresh_token": "<token>",
    "user": {
      "id": 1,
      "email": "user@example.com"
    }
  },
  "timestamp": "2026-07-31T00:00:00+00:00",
  "request_id": "<uuid>"
}
```

## AI analysis

### Analyze symptoms
Request:
```json
{
  "symptoms": ["fever", "cough"],
  "age": 35
}
```

Response:
```json
{
  "success": true,
  "message": "AI analysis completed successfully",
  "data": {
    "risk_level": "moderate"
  },
  "timestamp": "2026-07-31T00:00:00+00:00",
  "request_id": "<uuid>"
}
```
