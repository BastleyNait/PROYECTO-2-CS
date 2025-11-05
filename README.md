# Universidad Nacional de San Agustín de Arequipa

**Escuela Profesional de Ingeniería de Sistemas**

**Proyecto Grupal 2 — Aplicación de Proceso de Gestión de Calidad de Software**

- Curso: Calidad de Software
- Docente: JMSF
- Fecha: 5 de noviembre de 2025

## Integrantes

- Callocondo Garay Santiago Jesus
- Chirinos Negron Sebastian Arley
- Llerena Moron Gabriel David
- Lipa Toledo Enrique
- Mejia Ramos Piero Douglas
- Ramirez Melendres Paolo Sebastian
- Viza Cuti Rodrigo Estefano

## Resumen

Aplicación mínima y funcional para gestionar actividades de calidad de software usando el ciclo PDCA.

- Funcionalidad: registrar requisitos (Plan), casos de prueba y resultados (Do/Check), defectos y resolución (Act).
- Métricas PDCA: conteos por sección y gráficas (Chart.js) en la UI.
- Datos de demostración: el servidor inicia con tablas llenas por defecto.
- Pruebas: 3 casos (básico, intermedio, complejo) con `pytest`.
- Orquestación: `GNU Make` (herramienta listada en [awesome-sysadmin](https://github.com/awesome-foss/awesome-sysadmin)).

## Guía de instalación y ejecución

Requisitos:
- Python 3.10+
- `pip` disponible
- Opcional: `GNU Make` para orquestar tareas

Pasos rápidos:

```sh
python -m pip install -r requirements.txt
pytest -q
python app.py
```

Con `GNU Make` (opcional):

```sh
make install   # instala dependencias
make test      # ejecuta pruebas (3 casos)
make run       # levanta servidor
```

Acceso a la UI:

- URL local: `http://127.0.0.1:8000/`

Datos precargados (demo):

- Al iniciar el servidor, se cargan requisitos, casos (ok/falla) y defectos (abiertos/resueltos) para evitar ingreso manual.
- Para desactivar el seeding de demo:
  - Windows PowerShell: ``$env:SEED_DEMO=0; python app.py``
  - Linux/macOS: ``SEED_DEMO=0 python app.py``

## Pruebas

- Ejecutar: `pytest -q`
- Cobertura funcional:
  - Básico: crear requisito y listar.
  - Intermedio: vincular caso a requisito, marcar `ok`, validar métricas.
  - Complejo: caso `falla`, crear defecto y resolver, validar métricas.

## Herramienta del repositorio awesome-sysadmin usada

- `GNU Make` — Build automation (listada en awesome-sysadmin). Se usa para instalar, probar y ejecutar.

## Estructura del proyecto

```
app.py                 # servidor Flask, PDCA y seeding demo
templates/index.html   # UI (tema claro, tablas, gráficas Chart.js)
static/styles.css      # estilos
tests/test_app.py      # 3 casos de prueba
Makefile               # tareas con GNU Make
docs/                  # instalación/uso, arquitectura y diagrama de clases
presentacion.md        # resumen para exposición
```

## Licencia

Uso académico — sin licencia específica añadida.