from typing import List, Optional
from pydantic import BaseModel, ConfigDict

class Perfil(BaseModel):
    id: int
    idade: int
    endereco: str

    model_config = ConfigDict(from_attributes=True)

class PerfilCreate(BaseModel):
    idade: int
    endereco: str

class Estudante(BaseModel):
    id: int
    nome: str
    perfil: Optional[Perfil] = None

    class Config:
        from_attributes = True

class EstudanteCreate(BaseModel):
    nome: str
    email: str
    perfil: PerfilCreate

class Disciplina(BaseModel):
    id: int
    nome: str

    class Config:
        from_attributes = True

class DisciplinaCreate(BaseModel):
    nome: str

class Professor(BaseModel):
    id: int
    nome: str
    email: str
    disciplina: Optional[Disciplina] = None

    class Config:
        from_attributes = True

class ProfessorCreate(BaseModel):
    nome: str
    email: str
    disciplina_id: int