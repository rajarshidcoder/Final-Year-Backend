# Standard Structure for Basic FastAPI

```code
PROJECT_NAME/
├── .dockerignore
├── .env_sample
├── .gitignore
│
├── alembic/
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
│
├── alembic.ini
│
├── app/
│   ├── __init__.py
│   │
│   ├── api/
│   │   └── v1/
│   │       └── api.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── enums.py
│   │   ├── security.py
│   │   ├── exceptions.py
│   │   └── dependencies.py
│   │
│   ├── utils/
│   │   └── logger.py
│   │
│   ├── modules/
│   │   ├── common/
│   │   │   ├── base_models.py
│   │   │   ├── base_schemas.py
│   │   │   ├── base_service.py
│   │   │   └── responses.py
│   │   │
│   │   ├── users/
│   │   │   ├── models.py
│   │   │   ├── schemas.py
│   │   │   ├── service.py
│   │   │   └── router.py
│   │   │
│   │   └── products/
│   │       ├── models.py
│   │       ├── schemas.py
│   │       ├── service.py
│   │       └── router.py
│   │
│   └── main.py
│
├── docker-compose.yml
├── docker-entrypoint.sh
├── Dockerfile
└── requirements.txt
```
