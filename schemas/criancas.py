from pydantic import BaseModel
from date import date
from typing import Optional

class CriancasCreate(BaseModel):
    nome: str
    idade: int
    responsavel: str

class CriancasResponse(CriancasCreate)
    id: int
    atrasos: int
    bloqueada: bool