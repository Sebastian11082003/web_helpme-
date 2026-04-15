```mermaid
flowchart LR
    Donante((Donante))
    Fundacion((Fundación))

    UC1[Crear donación]
    UC2[Ver historial]
    UC3[Validar beneficiario]
    UC4[Asignar donación]

    Donante --> UC1
    Donante --> UC2
    Fundacion --> UC3
    Fundacion --> UC4

    classDef actor fill:#ffd166,stroke:#000;
    classDef usecase fill:#06d6a0,stroke:#000;

    class Donante,Fundacion actor;
    class UC1,UC2,UC3,UC4 usecase;
```
