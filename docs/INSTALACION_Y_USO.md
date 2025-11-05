# Instalación y Uso

Este documento guía la instalación y ejecución del aplicativo mínimo de gestión de calidad de software (PDCA).

## Prerrequisitos

- Python 3.10+
- `pip` disponible en su entorno
- Opcional: `GNU Make` (listado en awesome-sysadmin) para orquestar tareas

## Instalación

```sh
python -m pip install -r requirements.txt
```

Opcional, usando `GNU Make`:

```sh
make install
```

## Pruebas

Ejecute los 3 casos de prueba (básico, intermedio, complejo):

```sh
pytest -q
```

Opcional con `GNU Make`:

```sh
make test
```

## Ejecución

Levante el servidor web local:

```sh
python app.py
```

El servidor muestra un mensaje con la URL, por defecto `http://127.0.0.1:8000/`.

Opcional con `GNU Make`:

```sh
make run
```

## Uso

En la UI:
- Registre **Requisitos** (Plan)
- Cree y marque **Casos de Prueba** como `ok` o `falla` (Do/Check)
- Reporte y resuelva **Defectos** (Act)
- Observe las **Métricas PDCA** en la parte inferior

### Datos precargados (demo)

Al iniciar el servidor, la aplicación carga **datos de demostración** (requisitos, casos de prueba con resultados, y defectos abiertos/resueltos) para evitar que tenga que llenar manualmente.

Para desactivar el seeding de demo:

- PowerShell (Windows):

```powershell
$env:SEED_DEMO=0; python app.py
```

- Bash (Linux/macOS):

```bash
SEED_DEMO=0 python app.py
```

## Ejemplos de uso (paso a paso)

1) Plan — agregar requisitos

   - Título: `Login`
   - Descripción: `El sistema permite autenticación`
   - Resultado esperado: métricas `Plan.Requisitos = 1`

2) Do — crear casos y vincular a requisito

   - Caso: `Login correcto`
   - Pasos: `Ingresar usuario/clave válidos y enviar`
   - Esperado: `Redirige a panel`
   - Requisito ID: `1`
   - Métrica `Do.Casos = 1`

3) Check — marcar resultados

   - Marcar caso `Login correcto` como `ok`
   - Métricas: `Check.Pasados = 1`, `Check.Fallados = 0`

4) Act — gestionar defectos

   - Reportar defecto: `Error en validación`
   - Severidad: `alto`
   - Origen tipo: `caso`, Origen ID: `1`
   - Métricas: `Act.DefectosAbiertos = 1`
   - Resolver defecto
   - Métricas: `Act.DefectosAbiertos = 0`, `Act.DefectosResueltos = 1`

5) Gráficas

   - Se renderizan automáticamente (Chart.js) con los valores actuales.
   - Incluye: `Resumen PDCA (barras)`, `Resultados de Pruebas (pie)`, `Estado de Defectos (pie)`.

## Herramienta del listado awesome-sysadmin utilizada

- Se utiliza **GNU Make** para orquestar tareas de instalación, pruebas y ejecución.
- Referencia: lista `awesome-sysadmin` en su sección de Build automation.

## Notas de Calidad

- Proceso aplicado: ciclo **PDCA (Plan-Do-Check-Act)**
- Reutilización: uso de **GNU Make** como herramienta de orquestación del proceso (del repositorio awesome-sysadmin)