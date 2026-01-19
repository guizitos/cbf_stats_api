import pandas as pd
from typing import Optional
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "jogadores_rodadas.csv"

df = pd.read_csv(DATA_PATH)

# =========================
# TRATAMENTO DE DADOS
# =========================
df["posicao_nome"] = df["posicao_nome"].fillna("Desconhecida")
df["clube"] = df["clube"].fillna("Desconhecido")
df["apelido_jogador"] = df["apelido_jogador"].fillna("")
df = df.fillna(0)

MAPA_POSICOES = {
    "GOL": "Goleiro",
    "ZAG": "Zagueiro",
    "LAT": "Lateral",
    "MEI": "Meia",
    "ATA": "Atacante",
}

# =========================
# LISTAR JOGADORES
# =========================
def listar_jogadores(
    clube: Optional[str] = None,
    posicao: Optional[str] = None,
    rodada: Optional[int] = None,
    limite: int = 100
):
    resultado = df.copy()

    if clube:
        resultado = resultado[
            resultado["clube"].str.lower() == clube.lower()
        ]

    if posicao:
        posicao_normalizada = MAPA_POSICOES.get(posicao.upper(), posicao)
        resultado = resultado[
            resultado["posicao_nome"].str.lower() == posicao_normalizada.lower()
        ]

    if rodada is not None:
        resultado = resultado[
            resultado["rodada_id"] == rodada
        ]

    return resultado.head(limite).to_dict(orient="records")

# =========================
# DETALHE DO JOGADOR
# =========================
def detalhe_jogador(atleta_id: int):
    jogador = df[df["atleta_id"] == atleta_id]

    if jogador.empty:
        return {"erro": "Jogador nao encontrado"}

    return {
        "atleta_id": atleta_id,
        "nome_jogador": jogador.iloc[0]["nome_jogador"],
        "apelido_jogador": jogador.iloc[0]["apelido_jogador"],
        "clube": jogador.iloc[0]["clube"],
        "posicao_nome": jogador.iloc[0]["posicao_nome"],
        "media_pontos": round(jogador["pontuacao_fantasy"].mean(), 2),
        "max_pontos": jogador["pontuacao_fantasy"].max(),
        "min_pontos": jogador["pontuacao_fantasy"].min(),
        "gols_acumulado": int(jogador["G"].sum()),
        "assistencias_acumulado": int(jogador["A"].sum()),
        "desarmes_acumulado": int(jogador["DS"].sum()),
        "amarelos_acumulado": int(jogador["CA"].sum()),
        "vermelhos_acumulado": int(jogador["CV"].sum()),
        "jogos": jogador.sort_values("rodada_id").to_dict(orient="records")
    }


# =========================
# RODADAS DO JOGADOR
# =========================
def rodadas_jogador(atleta_id: int, limite: int = 10):
    jogador = df[df["atleta_id"] == atleta_id]

    if jogador.empty:
        return {"erro": "Jogador nao encontrado"}

    return (
        jogador.sort_values("rodada_id", ascending=False)
        .head(limite)
        .to_dict(orient="records")
    )


# =========================
# RANKING POR RODADA
# =========================
def ranking_rodada(rodada: int, limite: int):
    dados = df[df["rodada_id"] == rodada]

    if dados.empty:
        return [] 

    ranking = (
        dados.sort_values("pontuacao_fantasy", ascending=False)
        .head(limite)
    )

    return ranking.to_dict(orient="records")


# =========================
# TOP GOLS
# =========================
def top_gols(rodada: Optional[int] = None, limite: int = 10):
    dados = df.copy()

    if rodada is not None:
        dados = dados[dados["rodada_id"] == rodada]

    return (
        dados.groupby(
            ["atleta_id", "nome_jogador", "apelido_jogador", "clube", "posicao_nome"],
            as_index=False
        )["G"]
        .sum()
        .sort_values("G", ascending=False)
        .head(limite)
        .to_dict(orient="records")
    )


# =========================
# TOP ASSISTENCIAS (NOVO)
# =========================
def top_assistencias(
    rodada: Optional[int] = None,
    clube: Optional[str] = None,
    posicao: Optional[str] = None,
    limite: int = 10
):
    dados = df.copy()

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


# =========================
# TOP FINALIZACOES PERIGOSAS (NOVO)
# =========================
def top_finalizacoes_perigosas(
    rodada: Optional[int] = None,
    clube: Optional[str] = None,
    posicao: Optional[str] = None,
    limite: int = 10
):
    dados = df.copy()

    if rodada is not None:
        dados = dados[dados["rodada_id"] == rodada]

    if clube:
        dados = dados[dados["clube"].str.lower() == clube.lower()]

    if posicao:
        dados = dados[dados["posicao_nome"].str.lower() == posicao.lower()]

    # Finalizacoes perigosas = FD + FT
    if "FD" in dados.columns and "FT" in dados.columns:
        dados["finalizacoes_perigosas"] = dados["FD"] + dados["FT"]
    elif "FD" in dados.columns:
        dados["finalizacoes_perigosas"] = dados["FD"]
    else:
        dados["finalizacoes_perigosas"] = 0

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


# =========================
# TOP DESARMES
# =========================
def top_desarmes(rodada: Optional[int] = None, limite: int = 10):
    dados = df.copy()

    if rodada is not None:
        dados = dados[dados["rodada_id"] == rodada]

    return (
        dados.groupby(
            ["atleta_id", "nome_jogador", "apelido_jogador", "clube", "posicao_nome"],
            as_index=False
        )["DS"]
        .sum()
        .sort_values("DS", ascending=False)
        .head(limite)
        .to_dict(orient="records")
    )


# =========================
# TOP FALTAS COMETIDAS (NOVO)
# =========================
def top_faltas_cometidas(
    rodada: Optional[int] = None,
    clube: Optional[str] = None,
    posicao: Optional[str] = None,
    limite: int = 10
):
    dados = df.copy()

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


# =========================
# TOP JOGOS SEM GOL (NOVO)
# =========================
def top_jogos_sem_gol(rodada: Optional[int] = None, limite: int = 10):
    dados = df.copy()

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


# =========================
# COMPARACAO DE JOGADORES
# =========================
def comparar_jogadores(id1: int, id2: int):
    j1 = df[df["atleta_id"] == id1]
    j2 = df[df["atleta_id"] == id2]

    if j1.empty or j2.empty:
        return {"erro": "Um ou ambos os jogadores nao foram encontrados"}

    def resumo(jogador_df):
        return {
            "atleta_id": int(jogador_df.iloc[0]["atleta_id"]),
            "nome": jogador_df.iloc[0]["nome_jogador"],
            "apelido": jogador_df.iloc[0]["apelido_jogador"],
            "clube": jogador_df.iloc[0]["clube"],
            "posicao": jogador_df.iloc[0]["posicao_nome"],
            "pontuacao_total": round(jogador_df["pontuacao_fantasy"].sum(), 2),
            "media_pontuacao": round(jogador_df["pontuacao_fantasy"].mean(), 2),
            "gols": int(jogador_df["G"].sum()),
            "assistencias": int(jogador_df["A"].sum()),
            "desarmes": int(jogador_df["DS"].sum()),
            "jogos": int(jogador_df.shape[0])
        }

    return {
        "jogador1": resumo(j1),
        "jogador2": resumo(j2)
    }
