from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class PerfilUsuarioResponse(BaseModel):
    id_usuario: int
    nombre: str
    apellido: str
    email: str
    imagen_perfil: Optional[str]
    descripcion: Optional[str]
    fecha_registro: datetime
    coins: int
    LocalRanking: int
    NationalRanking: int

class PromptCreadoResponse(BaseModel):
    id_promptcreado: int
    titulo: str
    contenido: str
    descripcion: Optional[str]
    fecha_publicacion: datetime
    categoria_label: str
    categoria_icono: str
    likes_count: int
    comments_count: int
    is_liked_by_user: int

class PromptGuardadoResponse(BaseModel):
    id_promptcreado: int
    titulo: str
    contenido: str
    descripcion: Optional[str]
    fecha_publicacion: datetime
    autor_id: int
    autor_nombre: str
    autor_apellido: str
    categoria_label: str
    categoria_icono: str
    likes_count: int
    comments_count: int
    is_liked_by_user: int

class ToggleLikeResponse(BaseModel):
    is_liked: int
