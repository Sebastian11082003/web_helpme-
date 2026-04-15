```mermaid
flowchart TD
    A[Inicio] --> B[Donante crea donación]
    B --> C[Sistema registra donación]
    C --> D[Fundación consulta donaciones]
    D --> E{¿Beneficiario validado?}

    E -- Sí --> F[Asignar donación]
    F --> G[Entregar ayuda]
    G --> H[Actualizar estado]
    H --> I[Fin]

    E -- No --> J[Rechazar o validar]
    J --> D

    classDef process fill:#4cc9f0,stroke:#000;
    classDef decision fill:#f72585,color:#fff,stroke:#000;
    classDef final fill:#7209b7,color:#fff,stroke:#000;

    class A,I final;
    class E decision;
    class B,C,D,F,G,H,J process;
```
