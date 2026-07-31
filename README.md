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

## Notes

- No business logic has been implemented yet.
- The architecture is ready for future modules such as clinical reasoning, doctor recommendations, appointments, health memory, emergency intelligence, doctor brief generation, and QR health passports.
