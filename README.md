# 🎫 IT Support Ticket System

Un sistema de gestión de tickets de soporte técnico basado en consola, diseñado para simular el flujo de trabajo real de un departamento de IT (creación, diagnóstico y resolución de incidentes).

Este proyecto fue construido para aplicar principios sólidos de **Programación Orientada a Objetos (POO)** en Python.

## 🚀 Funcionalidades Principales

- **Ciclo de Vida del Ticket:** Los tickets nacen con estado "Pendiente", pasan a "En Proceso" y terminan "Finalizados".
- **Gestión de Prioridades:** Clasificación de incidentes (Alta, Media, Baja).
- **Asignación de Soluciones:** Registro de la solución técnica aplicada al cerrar el ticket.
- **Identificación Única:** Cada incidente posee un ID único y un usuario asociado.

## 🛠️ Tecnologías y Conceptos Aplicados

- **Lenguaje:** Python 3.x
- **Paradigma:** Programación Orientada a Objetos (POO)
    - **Clases y Objetos:** Modelado de entidades reales (`Ticket`).
    - **Encapsulamiento:** Protección de datos internos del ticket.
    - **Métodos de Instancia:** Lógica de negocio para cambiar estados (`empezar_soporte`, `resolver_ticket`).
- **Control de Flujo:** Validación de estados lógicos.

## 📂 Estructura del Proyecto

```text
it-support-ticket-system/
│
├── ticket.py      # La Clase Molde: Define qué es un ticket y sus reglas
├── main.py        # El Ejecutable: Simulación del uso del sistema
└── README.md      # Documentación
