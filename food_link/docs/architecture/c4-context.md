```mermaid
flowchart LR
    Donante[Donante]
    Plataforma[FoodLink Platform]
    Fundacion[Fundación]
    Beneficiario[Beneficiario]

    Donante -->|Registra donación| Plataforma
    Plataforma -->|Expone donaciones| Fundacion
    Fundacion -->|Gestiona ayuda| Beneficiario

    classDef actor fill:#ffd166,stroke:#000,stroke-width:2px,color:#000;
    classDef system fill:#118ab2,color:#fff,stroke:#000,stroke-width:2px;

    class Donante,Fundacion,Beneficiario actor;
    class Plataforma system;
```
