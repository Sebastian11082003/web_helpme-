```mermaid
sequenceDiagram
    participant D as Donante
    participant UI as Frontend
    participant API as Backend
    participant DB as DB
    participant F as Fundación

    D->>UI: Crear donación
    UI->>API: POST /donaciones
    API->>DB: Guardar donación
    DB-->>API: OK
    API-->>UI: Confirmación

    F->>UI: Consultar donaciones
    UI->>API: GET /donaciones
    API->>DB: Obtener datos
    DB-->>API: Datos
    API-->>UI: Lista

    F->>API: Asignar donación
    API->>DB: Guardar asignación

```
