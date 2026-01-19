from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional

from backend_api.services.jogadores_service import (
    listar_jogadores,
    detalhe_jogador,
    rodadas_jogador,
    ranking_rodada,
    top_gols,
    top_assistencias,
    top_finalizacoes_perigosas,
    top_desarmes,
    top_faltas_cometidas,
    top_jogos_sem_gol,
    comparar_jogadores,
)

app = FastAPI(
    title="CBF Stats API",
    description="API para analise de desempenho fantasy do Brasileirao",
    version="1.1.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Em producao, restrinja
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# ROOT
# =========================
@app.get("/")
def root():
    return {"status": "API CBF Stats rodando com sucesso!"}


# =========================
# JOGADORES
# =========================
@app.get("/jogadores")
def jogadores(
    clube: Optional[str] = None,
    posicao: Optional[str] = None,
    rodada: Optional[int] = None,
    limite: int = 100
):
    return listar_jogadores(
        clube=clube,
        posicao=posicao,
        rodada=rodada,
        limite=limite
    )


@app.get("/jogadores/{atleta_id}")
def jogador(atleta_id: int):
    return detalhe_jogador(atleta_id)


@app.get("/jogadores/{atleta_id}/rodadas")
def rodadas(atleta_id: int, limite: int = 5):
    return rodadas_jogador(atleta_id, limite)


# =========================
# RANKING
# =========================
@app.get("/ranking/rodada")
def ranking(rodada: int, limite: int = 50):
    return ranking_rodada(rodada, limite)


# =========================
# SCOUTS - ATAQUE
# =========================
@app.get("/scouts/ataque/top-gols")
def gols(rodada: Optional[int] = None, limite: int = 10):
    """Top gols da temporada ou rodada especifica"""
    return top_gols(rodada, limite)


@app.get("/scouts/ataque/top-assistencias")
def assistencias(
    rodada: Optional[int] = None,
    clube: Optional[str] = None,
    posicao: Optional[str] = None,
    limite: int = 10
):
    """Top assistencias da temporada ou rodada especifica"""
    return top_assistencias(rodada, clube, posicao, limite)


@app.get("/scouts/ataque/top-finalizacoes-perigosas")
def finalizacoes_perigosas(
    rodada: Optional[int] = None,
    clube: Optional[str] = None,
    posicao: Optional[str] = None,
    limite: int = 10
):
    """Top finalizacoes perigosas (FD + FT) da temporada ou rodada especifica"""
    return top_finalizacoes_perigosas(rodada, clube, posicao, limite)


# =========================
# SCOUTS - DEFESA
# =========================
@app.get("/scouts/defesa/top-desarmes")
def desarmes(rodada: Optional[int] = None, limite: int = 10):
    """Top desarmes da temporada ou rodada especifica"""
    return top_desarmes(rodada, limite)


@app.get("/scouts/defesa/top-faltas-cometidas")
def faltas_cometidas(
    rodada: Optional[int] = None,
    clube: Optional[str] = None,
    posicao: Optional[str] = None,
    limite: int = 10
):
    """Top faltas cometidas (FC) da temporada ou rodada especifica"""
    return top_faltas_cometidas(rodada, clube, posicao, limite)


@app.get("/scouts/defesa/top-jogos-sem-gol")
def jogos_sem_gol(rodada: Optional[int] = None, limite: int = 10):
    """Top jogos sem gol (SG) para defensores (GOL, ZAG, LAT)"""
    return top_jogos_sem_gol(rodada, limite)


# =========================
# COMPARACAO DE JOGADORES
# =========================
@app.get("/comparacao")
def comparacao(
    id_jogador1: int,
    id_jogador2: int
):
    """
    Compara dois jogadores com base em:
    - Pontuacao total
    - Media de pontos
    - Gols
    - Assistencias
    - Desarmes
    """
    return comparar_jogadores(id_jogador1, id_jogador2)
