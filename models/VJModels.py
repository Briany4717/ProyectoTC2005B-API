from pydantic import BaseModel

class ProblemSchema(BaseModel):
    id_problema: int
    nombre: str
    problema: str
    dialogo: str
    solucion: int

class TareaSchema(BaseModel):
    id_tarea: int
    desc_tarea: str

class HerramientaSchema(BaseModel):
    id_herramienta: int
    nombre_herramienta: str
    descripcion_herramienta: str