import os
from dotenv import load_dotenv
from flask import Flask, jsonify

from routes.routes import api_bp

load_dotenv()


def create_app() -> Flask:
    app = Flask(__name__)
    app.json.sort_keys = False
    app.register_blueprint(api_bp)

    @app.get("/")
    def root():
        return jsonify({
            "mensaje": "API combinada jalando :D",
            "endpoints": {
                "auth":      ["/authenticate"],
                "rich":      ["/glotonesPromptInformation", "/comments"],
                "fabri":     ["/insertarPrompt", "/preguntasOrdenamiento", "/respuestasDePregunta/<id>"],
                "didi":      ["/PromptCategories", "/savedPrompts/<id>", "/promptsByCategory/<id>", "/savePrompt"],
                "brian":     ["/LE/problemas", "/LE/tareas", "/LE/herramientas",
                              "/usuarios/<id>/perfil", "/usuarios/<id>/prompts/creados",
                              "/usuarios/<id>/prompts/guardados", "/prompts/buscar",
                              "/prompts/<id>/like"],
                "erik":      ["/preguntas", "/preguntas/todas"],
            }
        })

    return app


app = create_app()


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        ssl_context="adhoc",
        debug=True,
    )