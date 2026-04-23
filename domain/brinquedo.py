from dataclass import dataclass
from datatime import datatime
from typimg import 

@dataclass
class brinquedo:
    id: int
    nome: str
    categoria: str
    faixa_etaria_minima: int
    disponivel: bool = True