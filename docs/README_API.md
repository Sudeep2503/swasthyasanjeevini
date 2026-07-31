# API platform documentation

## Overview

MediPilot AI exposes versioned REST endpoints under `/api/v1`.

## Swagger UI

Open the interactive documentation at `/docs`.

## Health endpoints

- `GET /health`
- `GET /ready`
- `GET /live`

## Authentication

Use the `Authorization: Bearer <token>` header for protected endpoints.

## Developer utilities

- See [docs/openapi.yaml](openapi.yaml)
- See [docs/postman_collection.json](postman_collection.json)
- See [docs/environment.example.json](environment.example.json)
- See [docs/api_examples.md](api_examples.md)
