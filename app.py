import os
import re  
from dotenv import load_dotenv
from flask import Flask, jsonify

from routes.routes import api_bp
from flask_cors import CORS

load_dotenv()

CORS_REGEX_ALLOW = r"^https?://(localhost|127\.0\.0\.1|10\.22\.\d{1,3}\.\d{1,3})(:\d+)?$"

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
                "fabri":     ["/insertarPrompt", "/preguntasOrdenamiento", "/respuestasDePregunta/<id>", "/PromptCategoriesConId"],
                "didi":      ["/PromptCategories", "/savedPrompts/<id>", "/promptsByCategory/<id>", "/savePrompt"],
                "brian":     ["/LE/problemas", "/LE/tareas", "/LE/herramientas",
                              "/usuarios/<id>/perfil", "/usuarios/<id>/prompts/creados",
                              "/usuarios/<id>/prompts/guardados", "/prompts/buscar",
                              "/prompts/<id>/like"],
                "erik":      ["/preguntas", "/preguntas/todas","/usuarios/resumen" ],
            }
        })

    return app


app = create_app()


CORS(app, resources={r"/*": {
    "origins": re.compile(CORS_REGEX_ALLOW),
    "supports_credentials": True
}})

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        ssl_context="adhoc",
        debug=True,
    )