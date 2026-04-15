# FoodLink 🍽️

## Descripción

FoodLink es una plataforma web intermediaria que conecta donantes con fundaciones para distribuir ayuda a poblaciones vulnerables.

## 🚀 Ejecución con Docker

```bash
docker-compose up --build
```

## Arquitectura

- Frontend: React
- Backend: Flask
- DB: PostgreSQL
- Infraestructura: Docker

## Objetivo

- Reducir el desperdicio de alimentos y mejorar la distribución de ayudas mediante tecnología.

---

# 🐳 docker-compose.yml

```yaml
version: "3.9"

services:
  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    depends_on:
      - backend

  backend:
    build: ./backend
    ports:
      - "5000:5000"
    environment:
      - DATABASE_URL=postgresql://postgres:postgres@db:5432/foodlink
    depends_on:
      - db

  db:
    image: postgres:15
    environment:
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
      POSTGRES_DB: foodlink
    ports:
      - "5432:5432"
```
