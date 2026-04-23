from pydantic import BaseModel
from date import date
from typing import Optional

class EmprestimoCreate(BaseModel):
    crianca_id: int
    brinquedo_id: int
    dias_emprestimo: int = 7