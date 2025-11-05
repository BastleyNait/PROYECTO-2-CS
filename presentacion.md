# Presentación — Proyecto Grupal 2 (UNSA-EPIS)

## Objetivo
- Aplicación mínima para gestionar actividades de calidad de software (PDCA).

## Estrategia
- Ejecutar herramienta del repositorio awesome-sysadmin: **GNU Make** para orquestar tareas.
- Diseñar funcionalidad básica: requisitos, casos de prueba, defectos, métricas PDCA.
- Aplicar proceso PDCA en el flujo (Plan-Do-Check-Act).

## Funcionalidad
- Registro y listado de requisitos.
- Casos de prueba vinculados y resultado (ok/falla).
- Defectos con severidad y estado (abierto/resuelto).
- Métricas en tiempo real por secciones PDCA.

## Pruebas
- 3 casos con `pytest`: básico, intermedio, complejo (incluye defectos y resolución).

## Arquitectura
- Monolito Flask, UI HTML/Jinja, datos en memoria.
- Clase `QualityProcess` centraliza lógica y métricas.

## Entregables
- Aplicativo ejecutable localmente.
- Documentación: instalación/uso, arquitectura y diagrama de clases.
- Código reutilizable y simple.

## Cómo ejecutar
```sh
make install  # o python -m pip install -r requirements.txt
make test     # o pytest -q
make run      # o python app.py
```