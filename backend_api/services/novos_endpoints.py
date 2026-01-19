# ============================
#  TOP ASSISTÊNCIAS (NOVO)
# ============================
from typing import Optional


def top_assistencias(rodada: Optional[int] = None, clube: Optional[str] = None, posicao: Optional[str] = None, limite: int = 10):
    dados = df.copy() # type: ignore
    
    if rodada is not None:
        dados = dados[dados["rodada_id"] == rodada]
    
    if clube:
        dados = dados[dados["clube"].str.lower() == clube.lower()]
    
    if posicao:
        dados = dados[dados["posicao_nome"].str.lower() == posicao.lower()]
    
    return (
        dados.groupby(
            ["atleta_id", "nome_jogador", "apelido_jogador", "clube", "posicao_nome"],
            as_index=False
        )["A"]
        .sum()
        .sort_values("A", ascending=False)
        .head(limite)
        .to_dict(orient="records")
    )


# ============================
#  TOP FINALIZAÇÕES PERIGOSAS (NOVO)
# ============================
def top_finalizacoes_perigosas(rodada: Optional[int] = None, clube: Optional[str] = None, posicao: Optional[str] = None, limite: int = 10):
    dados = df.copy() # type: ignore
    
    if rodada is not None:
        dados = dados[dados["rodada_id"] == rodada]
    
    if clube:
        dados = dados[dados["clube"].str.lower() == clube.lower()]
    
    if posicao:
        dados = dados[dados["posicao_nome"].str.lower() == posicao.lower()]
    
    # FD = Finalizações Defensivas, FT = Finalizações Técnicas
    # Métrica = FD + FT
    dados["finalizacoes_perigosas"] = dados.get("FD", 0) + dados.get("FT", 0)
    
    return (
        dados.groupby(
            ["atleta_id", "nome_jogador", "apelido_jogador", "clube", "posicao_nome"],
            as_index=False
        )["finalizacoes_perigosas"]
        .sum()
        .sort_values("finalizacoes_perigosas", ascending=False)
        .head(limite)
        .to_dict(orient="records")
    )


# ============================
#  TOP FALTAS COMETIDAS (NOVO)
# ============================
def top_faltas_cometidas(rodada: Optional[int] = None, clube: Optional[str] = None, posicao: Optional[str] = None, limite: int = 10):
    dados = df.copy() # type: ignore
    
    if rodada is not None:
        dados = dados[dados["rodada_id"] == rodada]
    
    if clube:
        dados = dados[dados["clube"].str.lower() == clube.lower()]
    
    if posicao:
        dados = dados[dados["posicao_nome"].str.lower() == posicao.lower()]
    
    return (
        dados.groupby(
            ["atleta_id", "nome_jogador", "apelido_jogador", "clube", "posicao_nome"],
            as_index=False
        )["FC"]
        .sum()
        .sort_values("FC", ascending=False)
        .head(limite)
        .to_dict(orient="records")
    )


# ============================
#  TOP JOGOS SEM GOL (NOVO)
# ============================
def top_jogos_sem_gol(rodada: Optional[int] = None, limite: int = 10):
    dados = df.copy() # type: ignore
    
    if rodada is not None:
        dados = dados[dados["rodada_id"] == rodada]
    
    # Apenas defensores (GOL, ZAG, LAT)
    posicoes_defesa = ["GOL", "ZAG", "LAT"]
    dados = dados[dados["posicao_nome"].isin(posicoes_defesa)]
    
    return (
        dados.groupby(
            ["atleta_id", "nome_jogador", "apelido_jogador", "clube", "posicao_nome"],
            as_index=False
        )["SG"]
        .sum()
        .sort_values("SG", ascending=False)
        .head(limite)
        .to_dict(orient="records")
    )
