```mermaid
flowchart LR

%% ===== DONANTES =====
subgraph DONANTES
    D1[Restaurantes\nExcedentes de comida]
    D2[Empresas\nDonaciones corporativas]
    D3[Personas\nDonaciones individuales]
end

%% ===== PLATAFORMA =====
subgraph FOODLINK[Plataforma FoodLink]
    P1[Gestión de donaciones\nRegistro y control]
    P2[Motor de asignación\nMatching oferta-demanda]
    P3[Gestión de beneficiarios\nValidación y registro]
    P4[Panel de trazabilidad\nSeguimiento e impacto]
end

%% ===== FUNDACIONES =====
subgraph FUNDACIONES
    F1[Organizaciones sociales\nGestión de ayuda]
end

%% ===== BENEFICIARIOS =====
subgraph BENEFICIARIOS
    B1[Familias vulnerables]
    B2[Comedores comunitarios]
    B3[Instituciones sociales]
end

%% ===== CONEXIONES =====
D1 --> P1
D2 --> P1
D3 --> P1

P1 --> P2
P2 --> F1
F1 --> P3
P3 --> B1
P3 --> B2
P3 --> B3

P2 --> P4
P3 --> P4

%% ===== ESTILOS =====
classDef donor fill:#2a9d8f,color:#fff,stroke:#000,stroke-width:2px;
classDef system fill:#3a0ca3,color:#fff,stroke:#000,stroke-width:2px;
classDef foundation fill:#f4a261,color:#000,stroke:#000,stroke-width:2px;
classDef beneficiary fill:#e76f51,color:#fff,stroke:#000,stroke-width:2px;

class D1,D2,D3 donor;
class P1,P2,P3,P4 system;
class F1 foundation;
class B1,B2,B3 beneficiary;
```
