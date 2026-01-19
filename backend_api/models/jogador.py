from pydantic import BaseModel
from typing import Optional

class JogadorRodada(BaseModel):
    atleta_id: int

    nome_jogador: str
    apelido_jogador: str
    apelido_abreviado_jogador: str

    clube: str

    posicao_nome: Optional[str] = None
    posicao_id: int

    rodada_id: int
    pontuacao_fantasy: float

    # 🟢 Scouts defensivos
    DS: int = 0   # Desarmes
    DE: int = 0   # Defesas
    SG: int = 0   # Saldo de gols
    GC: int = 0   # Gol contra

    # 🟡 Scouts disciplinares
    FC: int = 0   # Falta cometida
    CA: int = 0   # Cartão amarelo
    CV: int = 0   # Cartão vermelho

    # 🔵 Scouts ofensivos
    G: int = 0    # Gol
    A: int = 0    # Assistência
    FS: int = 0   # Finalização sofrida
    FF: int = 0   # Falta sofrida
    FT: int = 0   # Finalização na trave
    FD: int = 0   # Finalização defendida

    # 🟣 Outros
    PC: int = 0   # Pênalti cometido
    DP: int = 0   # Defesa de pênalti
    GS: int = 0   # Gol sofrido
    PP: int = 0   # Pênalti perdido
    PS: int = 0   # Pênalti sofrido
    V: int = 0    # Vitória
    I: int = 0    # Impedimento

