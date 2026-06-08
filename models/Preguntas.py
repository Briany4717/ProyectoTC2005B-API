class Preguntas:
    id_pregunta: int
    contenido: str

    def __init__(self, id_pregunta, contenido):
        self.id_pregunta = id_pregunta
        self.contenido = contenido

    def to_dict(self):
        return {
            "id_pregunta": self.id_pregunta,
            "contenido": self.contenido
        }