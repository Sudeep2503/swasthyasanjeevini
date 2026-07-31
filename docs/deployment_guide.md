# Deployment guide

## Docker

```bash
docker build -t medipilot-backend .
docker run -p 5000:5000 medipilot-backend
```

## Docker Compose

```bash
docker compose up --build
```

## Render / Railway / AWS EC2 / DigitalOcean

1. Set environment variables from .env.example.
2. Set `FLASK_ENV=production` and disable debug mode.
3. Run the app with Gunicorn via the Docker image or a process manager.
4. Point the ingress service to port 5000.
5. Configure managed MySQL and Redis for persistence and caching.
