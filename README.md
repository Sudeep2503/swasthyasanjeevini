# MediPilot AI Backend

This project provides a production-oriented Flask backend architecture for the MediPilot AI platform.

## Structure

- app/: application factory and extension wiring
- config.py: environment-based application configuration
- routes/: Flask blueprints
- models/: SQLAlchemy ORM models
- services/: business logic orchestration
- ai/: AI engine modules
- database/: migration support
- middleware/: request middleware and error handlers
- utils/: helper functions
- schemas/: serialization schemas
- static/: static assets
- uploads/: file upload storage
- logs/: runtime logs

## Run

```bash
python app.py
```

## API platform improvements

- Versioned API prefix: /api/v1
- Swagger UI: /docs
- Health endpoints: /health, /ready, /live
- Standardized success/error envelopes with timestamp and request_id
- Security headers and request validation middleware
- Developer docs and example payloads in the docs/ folder

## API docs

- OpenAPI spec: [docs/openapi.yaml](docs/openapi.yaml)
- Postman collection: [docs/postman_collection.json](docs/postman_collection.json)
- Environment example: [docs/environment.example.json](docs/environment.example.json)
- API examples: [docs/api_examples.md](docs/api_examples.md)

## Symptom analyzer fallback

The symptom analyzer now uses a local rule-based fallback when the configured AI provider is unavailable, so users still receive suggestions instead of a server error.
