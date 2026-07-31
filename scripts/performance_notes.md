# Performance and scalability notes

- Use the production Docker image with Gunicorn workers for horizontal scaling.
- Prefer database connection pooling in a managed MySQL deployment.
- Keep pagination and lazy-loading patterns for large result sets.
- Cache frequently requested read-only data in Redis when volume grows.
- Monitor application, error, access, and AI logs separately for faster debugging.
