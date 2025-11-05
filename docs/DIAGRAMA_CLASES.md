# Diagrama de Clases (simplificado)

```
-----------------------------+
|        QualityProcess       |
-----------------------------+
| - _req_id: int              |
| - _case_id: int             |
| - _defect_id: int           |
| - requisitos: List[Dict]    |
| - casos: List[Dict]         |
| - defectos: List[Dict]      |
-----------------------------+
| + add_requisito(...) -> dct |
| + add_caso(...) -> dct      |
| + marcar_caso(...) -> dct   |
| + add_defecto(...) -> dct   |
| + resolver_defecto(...)     |
| + pdca_metrics() -> dict    |
-----------------------------+
```

- Se modela con estructuras simples (dicts) para minimizar complejidad.
- La app Flask usa una instancia global `quality: QualityProcess`.