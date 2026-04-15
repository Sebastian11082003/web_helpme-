```mermaid
erDiagram
USUARIO ||--o{ DONACION : realiza
DONACION ||--|| ASIGNACION : tiene
ASIGNACION ||--|| BENEFICIARIO : asigna
FUNDACION ||--o{ BENEFICIARIO : gestiona

    USUARIO {
        int id
        string nombre
        string email
        string rol
    }

    DONACION {
        int id
        string tipo
        float cantidad
        string estado
    }

    BENEFICIARIO {
        int id
        string nombre
        string tipo
        boolean validado
    }

    FUNDACION {
        int id
        string nombre
    }

    ASIGNACION {
        int id
        int donacion_id
        int beneficiario_id
    }
```
