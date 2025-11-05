import json
import os
import sys

# Asegurar que la carpeta del proyecto esté en el PYTHONPATH
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import app as app_module


def build_client():
    # Reiniciar estado global para cada prueba
    app_module.quality = app_module.QualityProcess()
    app = app_module.create_app()
    return app.test_client()


def test_basico_crear_requisito():
    client = build_client()
    resp = client.post(
        "/requisitos",
        json={"titulo": "Login", "descripcion": "El sistema permite autenticación"},
    )
    assert resp.status_code == 201

    listado = client.get("/api/requisitos").get_json()
    assert len(listado) == 1
    assert listado[0]["titulo"] == "Login"


def test_intermedio_caso_ok_y_metricas_pdca():
    client = build_client()
    # requisito
    req = client.post(
        "/requisitos",
        json={"titulo": "Registro", "descripcion": "El sistema registra usuarios"},
    ).get_json()

    # caso vinculado al requisito
    caso = client.post(
        "/casos",
        json={
            "titulo": "Caso registro exitoso",
            "pasos": "Completar formulario y enviar",
            "esperado": "Usuario creado",
            "requisito_id": req["id"],
        },
    ).get_json()

    # marcar caso como ok
    m = client.post(f"/casos/{caso['id']}/marcar", json={"resultado": "ok"})
    assert m.status_code == 200

    metrics = client.get("/api/pdca").get_json()
    assert metrics["do"]["casos"] == 1
    assert metrics["check"]["pasados"] == 1
    assert metrics["check"]["fallados"] == 0


def test_complejo_falla_y_defecto_resuelto():
    client = build_client()

    # Crear dos casos
    c1 = client.post(
        "/casos",
        json={
            "titulo": "Caso A",
            "pasos": "A",
            "esperado": "OK",
        },
    ).get_json()

    c2 = client.post(
        "/casos",
        json={
            "titulo": "Caso B",
            "pasos": "B",
            "esperado": "OK",
        },
    ).get_json()

    # Marcar uno como ok y otro como falla
    client.post(f"/casos/{c1['id']}/marcar", json={"resultado": "ok"})
    client.post(f"/casos/{c2['id']}/marcar", json={"resultado": "falla"})

    # Crear un defecto y resolverlo
    d = client.post(
        "/defectos",
        json={"titulo": "Bug en B", "severidad": "alto", "origen_tipo": "caso", "origen_id": c2["id"]},
    ).get_json()
    client.post(f"/defectos/{d['id']}/resolver")

    metrics = client.get("/api/pdca").get_json()
    assert metrics["check"]["pasados"] == 1
    assert metrics["check"]["fallados"] == 1
    assert metrics["act"]["defectos_abiertos"] == 0
    assert metrics["act"]["defectos_resueltos"] == 1