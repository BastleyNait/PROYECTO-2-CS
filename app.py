import os
from flask import Flask, jsonify, request, render_template, redirect, url_for


class QualityProcess:
    def __init__(self):
        self._req_id = 1
        self._case_id = 1
        self._defect_id = 1
        self.requisitos = []
        self.casos = []
        self.defectos = []

    # Requisitos
    def add_requisito(self, titulo, descripcion):
        req = {
            "id": self._req_id,
            "titulo": titulo,
            "descripcion": descripcion,
            "estado": "creado",
        }
        self._req_id += 1
        self.requisitos.append(req)
        return req

    # Casos de prueba
    def add_caso(self, titulo, pasos, esperado, requisito_id=None):
        caso = {
            "id": self._case_id,
            "titulo": titulo,
            "pasos": pasos,
            "esperado": esperado,
            "resultado": None,  # ok | falla | None
            "requisito_id": requisito_id,
        }
        self._case_id += 1
        self.casos.append(caso)
        return caso

    def marcar_caso(self, caso_id, resultado):
        for c in self.casos:
            if c["id"] == caso_id:
                c["resultado"] = resultado
                return c
        return None

    # Defectos
    def add_defecto(self, titulo, severidad, origen_tipo=None, origen_id=None):
        defecto = {
            "id": self._defect_id,
            "titulo": titulo,
            "severidad": severidad,  # bajo | medio | alto
            "estado": "abierto",  # abierto | resuelto
            "origen_tipo": origen_tipo,  # requisito | caso | None
            "origen_id": origen_id,
        }
        self._defect_id += 1
        self.defectos.append(defecto)
        return defecto

    def resolver_defecto(self, defecto_id):
        for d in self.defectos:
            if d["id"] == defecto_id:
                d["estado"] = "resuelto"
                return d
        return None

    # Métricas simples PDCA
    def pdca_metrics(self):
        total_requisitos = len(self.requisitos)
        total_casos = len(self.casos)
        passed = sum(1 for c in self.casos if c["resultado"] == "ok")
        failed = sum(1 for c in self.casos if c["resultado"] == "falla")
        open_defects = sum(1 for d in self.defectos if d["estado"] == "abierto")
        resolved_defects = sum(1 for d in self.defectos if d["estado"] == "resuelto")
        return {
            "plan": {
                "requisitos": total_requisitos,
            },
            "do": {
                "casos": total_casos,
            },
            "check": {
                "pasados": passed,
                "fallados": failed,
            },
            "act": {
                "defectos_abiertos": open_defects,
                "defectos_resueltos": resolved_defects,
            },
        }


quality = QualityProcess()


def create_app():
    app = Flask(__name__)

    @app.route("/")
    def index():
        return render_template(
            "index.html",
            requisitos=quality.requisitos,
            casos=quality.casos,
            defectos=quality.defectos,
            metrics=quality.pdca_metrics(),
        )

    # API JSON
    @app.get("/api/requisitos")
    def api_requisitos():
        return jsonify(quality.requisitos)

    @app.get("/api/casos")
    def api_casos():
        return jsonify(quality.casos)

    @app.get("/api/defectos")
    def api_defectos():
        return jsonify(quality.defectos)

    @app.get("/api/pdca")
    def api_pdca():
        return jsonify(quality.pdca_metrics())

    # Formularios/acciones
    @app.post("/requisitos")
    def crear_requisito():
        data = request.form or request.json or {}
        titulo = data.get("titulo", "").strip()
        descripcion = data.get("descripcion", "").strip()
        req = quality.add_requisito(titulo, descripcion)
        if request.is_json:
            return jsonify(req), 201
        return redirect(url_for("index"))

    @app.post("/casos")
    def crear_caso():
        data = request.form or request.json or {}
        titulo = data.get("titulo", "").strip()
        pasos = data.get("pasos", "").strip()
        esperado = data.get("esperado", "").strip()
        requisito_id = data.get("requisito_id")
        try:
            requisito_id = int(requisito_id) if requisito_id else None
        except (TypeError, ValueError):
            requisito_id = None
        caso = quality.add_caso(titulo, pasos, esperado, requisito_id)
        if request.is_json:
            return jsonify(caso), 201
        return redirect(url_for("index"))

    @app.post("/casos/<int:caso_id>/marcar")
    def marcar_caso(caso_id):
        data = request.form or request.json or {}
        resultado = data.get("resultado")
        if resultado not in {"ok", "falla"}:
            return jsonify({"error": "resultado debe ser ok|falla"}), 400
        caso = quality.marcar_caso(caso_id, resultado)
        if not caso:
            return jsonify({"error": "caso no encontrado"}), 404
        if request.is_json:
            return jsonify(caso)
        return redirect(url_for("index"))

    @app.post("/defectos")
    def crear_defecto():
        data = request.form or request.json or {}
        titulo = data.get("titulo", "").strip()
        severidad = data.get("severidad", "medio").strip()
        if severidad not in {"bajo", "medio", "alto"}:
            severidad = "medio"
        origen_tipo = data.get("origen_tipo")
        origen_id = data.get("origen_id")
        try:
            origen_id = int(origen_id) if origen_id else None
        except (TypeError, ValueError):
            origen_id = None
        defecto = quality.add_defecto(titulo, severidad, origen_tipo, origen_id)
        if request.is_json:
            return jsonify(defecto), 201
        return redirect(url_for("index"))

    @app.post("/defectos/<int:defecto_id>/resolver")
    def resolver_defecto(defecto_id):
        defecto = quality.resolver_defecto(defecto_id)
        if not defecto:
            return jsonify({"error": "defecto no encontrado"}), 404
        if request.is_json:
            return jsonify(defecto)
        return redirect(url_for("index"))

    return app


def seed_demo_data():
    # Evitar reseed si ya hay datos
    if quality.requisitos or quality.casos or quality.defectos:
        return

    # Requisitos
    req_login = quality.add_requisito("Login", "Autenticación con usuario y contraseña")
    req_registro = quality.add_requisito("Registro", "Creación de cuenta con email único")
    req_recuperacion = quality.add_requisito("Recuperación", "Restablecimiento de contraseña por email")
    req_perfil = quality.add_requisito("Perfil", "Edición de datos de usuario")
    req_reportes = quality.add_requisito("Reportes", "Generación de reportes mensuales en PDF")
    req_export = quality.add_requisito("Exportación", "Exportar datos en CSV")
    req_notif = quality.add_requisito("Notificaciones", "Envío de notificaciones por email")
    req_seguridad = quality.add_requisito("Seguridad", "Bloqueo tras intentos fallidos")

    # Casos de prueba
    c_login_ok = quality.add_caso("Login correcto", "Ingresar credenciales válidas", "Redirige a panel", req_login["id"])
    c_login_fail = quality.add_caso("Login contraseña incorrecta", "Ingresar clave inválida", "Mensaje de error", req_login["id"])
    c_login_bloqueo = quality.add_caso("Bloqueo por intentos", "Tres intentos fallidos", "Cuenta bloqueada", req_seguridad["id"])

    c_reg_ok = quality.add_caso("Registro exitoso", "Completar formulario", "Usuario creado", req_registro["id"])
    c_reg_dup = quality.add_caso("Registro email duplicado", "Usar email existente", "Error de duplicado", req_registro["id"])

    c_rec_mail = quality.add_caso("Recuperación envía enlace", "Solicitar recuperación", "Email enviado", req_recuperacion["id"])
    c_rec_token = quality.add_caso("Token inválido", "Usar token expirado", "Solicitud rechazada", req_recuperacion["id"])

    c_perfil_edit = quality.add_caso("Editar perfil", "Actualizar teléfono", "Datos actualizados", req_perfil["id"])

    c_rep_pdf = quality.add_caso("Reporte mensual PDF", "Generar reporte", "PDF con datos", req_reportes["id"])
    c_rep_filtros = quality.add_caso("Errores de filtros", "Aplicar filtros inválidos", "Mensaje de validación", req_reportes["id"])

    c_export_csv = quality.add_caso("Exportación CSV", "Exportar listado", "CSV descargado", req_export["id"])

    c_notif_email = quality.add_caso("Notificación email", "Enviar evento", "Email recibido", req_notif["id"])

    # Resultados
    quality.marcar_caso(c_login_ok["id"], "ok")
    quality.marcar_caso(c_login_fail["id"], "falla")
    quality.marcar_caso(c_login_bloqueo["id"], "ok")
    quality.marcar_caso(c_reg_ok["id"], "ok")
    quality.marcar_caso(c_reg_dup["id"], "falla")
    quality.marcar_caso(c_rec_mail["id"], "ok")
    quality.marcar_caso(c_rec_token["id"], "falla")
    quality.marcar_caso(c_perfil_edit["id"], "ok")
    quality.marcar_caso(c_rep_pdf["id"], "ok")
    quality.marcar_caso(c_rep_filtros["id"], "falla")
    quality.marcar_caso(c_export_csv["id"], "ok")
    quality.marcar_caso(c_notif_email["id"], "ok")

    # Defectos (algunos abiertos y algunos resueltos)
    d_pass_spaces = quality.add_defecto("Contraseña con espacios", "alto", "caso", c_login_fail["id"])
    d_email_dup = quality.add_defecto("Validación email duplicado", "medio", "caso", c_reg_dup["id"])
    d_pdf_logo = quality.add_defecto("PDF sin logo", "bajo", "caso", c_rep_pdf["id"])
    d_csv_encoding = quality.add_defecto("CSV codificación errónea", "alto", "caso", c_export_csv["id"])
    d_mail_subject = quality.add_defecto("Email sin asunto", "medio", "caso", c_notif_email["id"])

    quality.resolver_defecto(d_email_dup["id"])
    quality.resolver_defecto(d_csv_encoding["id"])

if __name__ == "__main__":
    app = create_app()
    # Seeding por defecto (puede deshabilitarse con SEED_DEMO=0)
    if os.environ.get("SEED_DEMO", "1") == "1":
        seed_demo_data()
    port = int(os.environ.get("PORT", 8000))
    print(f"Servidor ejecutándose en http://127.0.0.1:{port}/")
    app.run(host="0.0.0.0", port=port, debug=False)