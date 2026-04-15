```mermaid
flowchart LR
    User[Usuario]
    Frontend[Frontend React]
    Backend[Backend API Flask]
    DB[(PostgreSQL DB)]

    User --> Frontend
    Frontend -->|HTTP REST| Backend
    Backend -->|SQL| DB

    classDef user fill:#90be6d,stroke:#000;
    classDef frontend fill:#43aa8b,color:#fff,stroke:#000;
    classDef backend fill:#577590,color:#fff,stroke:#000;
    classDef db fill:#f94144,color:#fff,stroke:#000;

    class User user;
    class Frontend frontend;
    class Backend backend;
    class DB db;

```
