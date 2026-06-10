import random
import os
import mysql.connector
from dotenv import load_dotenv

from database.db import get_db_connection
from models.Preguntas import Preguntas
from models.Respuestas import Respuestas

load_dotenv()


# ══════════════════════════════════════════════════════════════════════════════
# Auth — rich  (authenticateUser es idéntica en fabri; se queda una sola)
# ══════════════════════════════════════════════════════════════════════════════


def authenticateUser(email: str, password: str):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("Authenticate", (email, password))
    resultados = next(cursor.stored_results()).fetchall()
    cursor.close()
    conn.close()
    return resultados


def getPromptInformationGlotones():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("ObtenerInformacionPrompts")
    resultados = next(cursor.stored_results()).fetchall()
    cursor.close()
    conn.close()
    return resultados


def getAllComentsWithID():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("ObtenerComentarios")
    resultados = next(cursor.stored_results()).fetchall()
    cursor.close()
    conn.close()
    return resultados


# ══════════════════════════════════════════════════════════════════════════════
# Fabri
# ══════════════════════════════════════════════════════════════════════════════


def insertarPrompt_conSP(
    titulo: str, contenido: str, id_categoria: int, id_usuario: int
):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("InsertarPrompt", [titulo, contenido, id_categoria, id_usuario])
    resultado = []
    for res in cursor.stored_results():
        resultado = res.fetchall()
    conn.commit()
    cursor.close()
    conn.close()
    return resultado


def obtenerPreguntasOrdenamiento():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("PreguntasOrdenamiento")
    resultado = next(cursor.stored_results()).fetchall()
    cursor.close()
    conn.close()
    return [Preguntas(p["id_pregunta"], p["contenido"]) for p in resultado]


def obtenerRespuestasDePregunta(id_pregunta: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("RespuestasDePreguntas", [id_pregunta])
    resultado = next(cursor.stored_results()).fetchall()
    cursor.close()
    conn.close()
    return [
        Respuestas(r["id_respuesta"], r["contenido"], r["orden"]) for r in resultado
    ]

def obtenerCategoriasConId():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("ObtenerCategoriasConId")
    r = next(cursor.stored_results()).fetchall()
    cursor.close()
    conn.close()
    return r

# ══════════════════════════════════════════════════════════════════════════════
# Didi
# ══════════════════════════════════════════════════════════════════════════════


def fetchPromptCategories():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("ObtenerCategoriasPrompt")
    r = next(cursor.stored_results()).fetchall()
    cursor.close()
    conn.close()
    return r


def fetchSavedPrompts(id_usuario: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("ObtenerPromptsGuardados", [id_usuario])
    r = next(cursor.stored_results()).fetchall()
    cursor.close()
    conn.close()
    return r


def insertPrompt(id_usuario: int, id_prompt: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("GuardarPrompt", [id_usuario, id_prompt])
    r = next(cursor.stored_results()).fetchone()
    conn.commit()
    cursor.close()
    conn.close()
    if r:
        return {"message": list(r.values())[0]}
    raise Exception("Error al guardar el prompt")


def deleteGuardado(id_usuario: int, id_prompt: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.callproc("BorrarGuardado", [id_usuario, id_prompt])
    conn.commit()
    cursor.close()
    conn.close()


def fetchPromptsByCategories(id_category: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("ObtenerPromptsPorCategoria", [id_category])
    r = next(cursor.stored_results()).fetchall()
    cursor.close()
    conn.close()
    return r


# ══════════════════════════════════════════════════════════════════════════════
# Brian — sync mysql.connector
# ══════════════════════════════════════════════════════════════════════════════


def set_brian_pool(pool):
    pass  # kept for backwards compat with app.py import


def query_le_problemas():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("ObtenerLEProblemas")
    result = next(cursor.stored_results()).fetchall()
    cursor.close()
    conn.close()
    return random.sample(result, min(len(result), 15)) if result else []


def query_le_tareas():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("ObtenerLETareas")
    result = next(cursor.stored_results()).fetchall()
    cursor.close()
    conn.close()
    return random.sample(result, min(len(result), 15)) if result else []


def query_le_herramientas():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("ObtenerLEHerramientas")
    result = next(cursor.stored_results()).fetchall()
    cursor.close()
    conn.close()
    return result


def query_perfil_usuario(id_usuario: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("ObtenerPerfilUsuario", (id_usuario,))
    result = next(cursor.stored_results()).fetchone()
    cursor.close()
    conn.close()
    return result


def query_prompts_creados(id_usuario: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("ObtenerPromptsCreados", (id_usuario,))
    result = next(cursor.stored_results()).fetchall()
    cursor.close()
    conn.close()
    return result


def query_prompts_guardados(id_usuario: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("ObtenerPromptsGuardadosPorUsuario", (id_usuario,))
    result = next(cursor.stored_results()).fetchall()
    cursor.close()
    conn.close()
    return result


def query_buscar_prompts(
    id_usuario: int,
    search: str = "",
    sort: str = "default",
    page: int = 1,
    page_size: int = 10,
):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("BuscarPrompts", (id_usuario, search, sort, page, page_size))
    result = next(cursor.stored_results()).fetchall()
    cursor.close()
    conn.close()
    return result


def query_comprar_cancion(id_usuario: int, id_cancion: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("ComprarCancion", (id_usuario, id_cancion))
    result = next(cursor.stored_results()).fetchone()
    conn.commit()
    cursor.close()
    conn.close()
    return result


def query_canciones_compradas_usuario(id_usuario: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("ObtenerCancionesCompradasUsuario", (id_usuario,))
    result = next(cursor.stored_results()).fetchall()
    cursor.close()
    conn.close()
    return result


def query_canciones_compras_usuario(id_usuario: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("ObtenerCancionesComprasUsuario", (id_usuario,))
    result = next(cursor.stored_results()).fetchall()
    cursor.close()
    conn.close()
    return result


def query_toggle_like(id_usuario: int, id_prompt: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("ToggleLikeProfile", (id_usuario, id_prompt))
    result = next(cursor.stored_results()).fetchone()
    conn.commit()
    cursor.close()
    conn.close()
    return result


# ══════════════════════════════════════════════════════════════════════════════
# Erik — mysql.connector síncrono con su propia DB
# ══════════════════════════════════════════════════════════════════════════════


def fetchPreguntas():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT
            id_pregunta, numero_pregunta, categoria, pregunta,
            opcion_a, opcion_b, opcion_c, opcion_d,
            respuesta_correcta, explicacion
        FROM PreguntasJuego
        WHERE activa = 1
        ORDER BY RAND()
    """)
    r = cursor.fetchall()
    cursor.close()
    conn.close()
    return r


def fetchTodasPreguntas():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT * FROM PreguntasJuego
        WHERE activa = 1
        ORDER BY numero_pregunta
    """)
    r = cursor.fetchall()
    cursor.close()
    conn.close()
    return r

def query_resumen_usuarios():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.callproc("sp_resumen_usuarios")
    result = next(cursor.stored_results()).fetchall()
    cursor.close()
    conn.close()
    return result

# ══════════════════════════════════════════════════════════════════════════════
# Monedas
# ══════════════════════════════════════════════════════════════════════════════
def query_add_coins(id_usuario: int, cantidad: int, tipo_movimiento: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.callproc("AgregarMonedas", (id_usuario, cantidad, tipo_movimiento))
    conn.commit()
    
    resultado = 0
    for res in cursor.stored_results():
        rows = res.fetchall()
        if rows:
            resultado = rows[0]["resultado"]
            
    cursor.close()
    conn.close()
    return resultado


def query_quit_coins(id_usuario: int, cantidad: int, id_prompt: int, tipo_movimiento: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.callproc("RestarMonedas", (id_usuario, cantidad, id_prompt, tipo_movimiento))
    conn.commit()
    
    resultado = 0
    for res in cursor.stored_results():
        rows = res.fetchall()
        if rows:
            resultado = rows[0]["resultado"]
            
    cursor.close()
    conn.close()
    return resultado


def query_get_user_coins(id_usuario: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.callproc("ObtenerMonedasUsuario", (id_usuario,))
    
    monedas_totales = 0
    for res in cursor.stored_results():
        row = res.fetchone()
        if row:
            monedas_totales = row["monedas_totales"]
            
    cursor.close()
    conn.close()
    return monedas_totales