import traceback
from flask import Blueprint, request, jsonify
from services.services import (
    # fabri
    insertarPrompt_conSP,
    obtenerPreguntasOrdenamiento,
    obtenerRespuestasDePregunta,
    obtenerCategoriasConId,
    # didi
    fetchPromptCategories,
    fetchSavedPrompts,
    insertPrompt,
    fetchPromptsByCategories,
    deleteGuardado,
    # brian
    query_comprar_cancion,
    query_canciones_compradas_usuario,
    query_canciones_compras_usuario,
    query_le_problemas,
    query_le_tareas,
    query_le_herramientas,
    query_perfil_usuario,
    query_prompts_creados,
    query_prompts_guardados,
    query_buscar_prompts,
    query_toggle_like,
    # rich / auth
    authenticateUser,
    getPromptInformationGlotones,
    getAllComentsWithID,
    # erik
    fetchPreguntas,
    fetchTodasPreguntas,
    query_resumen_usuarios,
    # Monedas
    query_add_coins,
    query_quit_coins,
    query_get_user_coins,
)

api_bp = Blueprint("api", __name__)


# ── Auth (rich) ───────────────────────────────────────────────────────────────

@api_bp.post("/authenticate")
def authenticate():
    data = request.get_json()
    return jsonify(authenticateUser(data["email"], data["password"]))


# ── Rich ──────────────────────────────────────────────────────────────────────

@api_bp.get("/glotonesPromptInformation")
def glotones_prompt_information():
    return jsonify(getPromptInformationGlotones())


@api_bp.get("/comments")
def comentarios():
    return jsonify(getAllComentsWithID())


# ── Fabri ─────────────────────────────────────────────────────────────────────

@api_bp.post("/insertarPrompt")
def insertar_prompt():
    try:
        data = request.get_json()
        resultado = insertarPrompt_conSP(
            data["titulo"],
            data["contenido"],
            data["id_categoria"],
            data["id_usuario"],
        )
        return jsonify(resultado), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@api_bp.get("/preguntasOrdenamiento")
def get_preguntas_ordenamiento():
    try:
        result = obtenerPreguntasOrdenamiento()
        return jsonify([r.to_dict() for r in result]), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@api_bp.get("/respuestasDePregunta/<int:id_pregunta>")
def get_respuestas_de_pregunta(id_pregunta):
    try:
        result = obtenerRespuestasDePregunta(id_pregunta)
        return jsonify([r.to_dict() for r in result]), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@api_bp.get("/PromptCategoriesConId")
def get_prompt_categories_con_id():
    try:
        return jsonify(obtenerCategoriasConId()), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ── Didi ──────────────────────────────────────────────────────────────────────

@api_bp.get("/PromptCategories")
def get_prompt_categories():
    try:
        return jsonify(fetchPromptCategories()), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@api_bp.get("/savedPrompts/<int:id_usuario>")
def saved_prompts(id_usuario):
    try:
        return jsonify(fetchSavedPrompts(id_usuario)), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@api_bp.get("/promptsByCategory/<int:id_category>")
def prompts_by_category(id_category):
    try:
        return jsonify(fetchPromptsByCategories(id_category)), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@api_bp.delete("/savedPrompts/<int:id_usuario>/<int:id_prompt>")
def delete_guardado(id_usuario, id_prompt):
    try:
        deleteGuardado(id_usuario, id_prompt)
        return jsonify({"message": "Prompt eliminado de guardados"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@api_bp.post("/savePrompt")
def save_prompt():
    try:
        data = request.get_json()
        return jsonify(insertPrompt(data["id_usuario"], data["id_prompt"]))
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ── Brian ─────────────────────────────────────────────────────────────────────

@api_bp.post("/usuarios/<int:id_usuario>/canciones/<int:id_cancion>/comprar")
def comprar_cancion(id_usuario, id_cancion):
    try:
        return jsonify(query_comprar_cancion(id_usuario, id_cancion)), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


@api_bp.get("/usuarios/<int:id_usuario>/canciones/compradas")
def get_canciones_compradas_usuario(id_usuario):
    try:
        return jsonify(query_canciones_compradas_usuario(id_usuario)), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


@api_bp.get("/usuarios/<int:id_usuario>/canciones/compras")
def get_canciones_compras_usuario(id_usuario):
    try:
        return jsonify(query_canciones_compras_usuario(id_usuario)), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


@api_bp.get("/LE/problemas")
def get_le_problemas():
    try:
        return jsonify(query_le_problemas()), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


@api_bp.get("/LE/tareas")
def get_le_tareas():
    try:
        return jsonify(query_le_tareas()), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


@api_bp.get("/LE/herramientas")
def get_le_herramientas():
    try:
        return jsonify(query_le_herramientas()), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


@api_bp.get("/usuarios/<int:id_usuario>/perfil")
def get_perfil_usuario(id_usuario):
    try:
        result = query_perfil_usuario(id_usuario)
        if not result:
            return jsonify({"error": "Usuario no encontrado"}), 404
        return jsonify(result), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


@api_bp.get("/usuarios/<int:id_usuario>/prompts/creados")
def get_prompts_creados(id_usuario):
    try:
        return jsonify(query_prompts_creados(id_usuario)), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


@api_bp.get("/usuarios/<int:id_usuario>/prompts/guardados")
def get_prompts_guardados(id_usuario):
    try:
        return jsonify(query_prompts_guardados(id_usuario)), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


@api_bp.get("/prompts/buscar")
def buscar_prompts():
    try:
        id_usuario = request.args.get("id_usuario", type=int)
        if id_usuario is None:
            return jsonify({"error": "id_usuario requerido"}), 400
        result = query_buscar_prompts(
            id_usuario=id_usuario,
            search=request.args.get("search", default=""),
            sort=request.args.get("sort", default="default"),
            page=request.args.get("page", default=1, type=int),
            page_size=max(1, min(request.args.get("page_size", default=10, type=int), 50)),
        )
        return jsonify(result), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


@api_bp.post("/prompts/<int:id_prompt>/like")
def toggle_like(id_prompt):
    try:
        id_usuario = request.args.get("id_usuario", type=int)
        if id_usuario is None:
            return jsonify({"error": "id_usuario requerido"}), 400
        return jsonify(query_toggle_like(id_usuario, id_prompt)), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


# ── Erik ──────────────────────────────────────────────────────────────────────

@api_bp.get("/preguntas")
def get_preguntas():
    try:
        return jsonify(fetchPreguntas()), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@api_bp.get("/preguntas/todas")
def get_todas_preguntas():
    try:
        return jsonify(fetchTodasPreguntas()), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@api_bp.get("/usuarios/resumen")
def get_resumen_usuarios():
    try:
        return jsonify(query_resumen_usuarios()), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500
    
# ── Monedas ──────────────────────────────────────────────────────────────────────
@api_bp.post("/agregarMonedas")
def post_agregar_monedas():
    try:
        data = request.get_json() or {}
        id_usuario = data.get("id_usuario")
        cantidad = data.get("cantidad")
        tipo_movimiento = data.get("tipo_movimiento")

        resultado = query_add_coins(id_usuario, cantidad, tipo_movimiento)
        return jsonify({"resultado": resultado}), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


@api_bp.post("/restarMonedas")
def post_restar_monedas():
    try:
        data = request.get_json() or {}
        id_usuario = data.get("id_usuario")
        cantidad = data.get("cantidad")
        id_prompt = data.get("id_prompt")
        tipo_movimiento = data.get("tipo_movimiento")

        if None in (id_usuario, cantidad, id_prompt, tipo_movimiento):
            return jsonify({"error": "Faltan campos requeridos en el JSON"}), 400

        resultado = query_quit_coins(id_usuario, cantidad, id_prompt, tipo_movimiento)
        return jsonify({"resultado": resultado}), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


@api_bp.get("/obtenerMonedas/<int:id_usuario>")
def get_monedas_usuario(id_usuario):
    try:
        balance = query_get_user_coins(id_usuario)
        return jsonify({"id_usuario": id_usuario, "monedas_totales": balance}), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500