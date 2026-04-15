```mermaid
classDiagram
    class Donante {
        id
        nombre
        email
    }

    class Donacion {
        id
        tipo
        cantidad
        estado
    }

    class Fundacion {
        id
        nombre
    }

    class Beneficiario {
        id
        nombre
        tipo
        validado
    }

    class Asignacion {
        id
        fecha
    }

    Donante "1" --> "N" Donacion : realiza
    Donacion "1" --> "1" Asignacion : se_asigna
    Asignacion "1" --> "1" Beneficiario : entrega_a
    Fundacion "1" --> "N" Beneficiario : gestiona
```
