# Arquitectura

Arquitectura minimalista en 3 capas para una app monolítica sencilla:

```
---------------------------+
|        Presentación       |
|  HTML (Jinja2) + CSS      |
-------------+-------------+
              |
              v
---------------------------+
|        Aplicación         |
| Flask (rutas y control)   |
| QualityProcess (lógica)   |
-------------+-------------+
              |
              v
---------------------------+
|        Datos              |
| Estructuras en memoria    |
| (listas/dicts)            |
---------------------------+
```

- Entrada: formularios HTML y endpoints JSON.
- Procesamiento: clase `QualityProcess` maneja requisitos, casos y defectos; calcula métricas PDCA.
- Salida: tablas y métricas renderizadas en la UI.

## Decisiones

- Se utiliza **GNU Make** para orquestar tareas de instalación, pruebas y ejecución (herramienta del repositorio awesome-sysadmin).
- Persistencia en memoria para simplicidad y rapidez de entrega.
- Pruebas con `pytest` para validar funcionalidad básica, intermedia y compleja.