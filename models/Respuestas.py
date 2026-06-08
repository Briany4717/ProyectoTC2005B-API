class Respuestas:
    id_respuesta: int
    contenido: str
    orden: int

    def __init__(self, id_respuesta, contenido, orden):
        self.id_respuesta = id_respuesta
        self.contenido = contenido
        self.orden = orden

    def to_dict(self):
        return {
            "id_respuesta": self.id_respuesta,
            "contenido": self.contenido,
            "orden": self.orden
        }