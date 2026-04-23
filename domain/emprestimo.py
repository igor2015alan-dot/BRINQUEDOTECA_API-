from dataclass import dataclass
from datatime import datatime
from typimg import Optional

@dataclass
class Emprestimo:
    id: in
    crianca_id: in
    brinquedo_id: int
    datas: date
    data_devolucao_prevista: date
    data_devolucao_real: Optional[date] = none
    status:str "ATIVO" # ATIVO OU CONCLUIDO
    multa: float = 0.0
