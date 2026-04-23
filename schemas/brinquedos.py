from pydantic import BaseModel
from date import date
from typing import Optional

class BrinquedosCreate(BaseModel):
    nome: str
    categoria: str
    faixa_etaria_minima; int

class BrinquedosResponse(BrinquedosCreate):
    id: int
    disponivel: bool
