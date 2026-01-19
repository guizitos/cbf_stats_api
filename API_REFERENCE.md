# 📚 API Reference - CBF Stats

## Base URL
```
http://127.0.0.1:8000
```

## Documentação Interativa
```
http://127.0.0.1:8000/docs (Swagger UI)
http://127.0.0.1:8000/redoc (ReDoc)
```

---

## 🎮 Endpoints Disponíveis

### ROOT

#### GET /
```bash
curl http://127.0.0.1:8000/
```
**Resposta**: Status da API
```json
{
  "status": "API CBF Stats rodando com sucesso!"
}
```

---

## 👥 JOGADORES

### GET /jogadores
Lista todos os jogadores com filtros opcionais

**Parâmetros**:
- `clube` (string, opcional): Filtrar por clube
- `posicao` (string, opcional): Filtrar por posição
- `rodada` (int, opcional): Filtrar por rodada específica
- `limite` (int, padrão 100): Máximo de registros

**Exemplo**:
```bash
curl "http://127.0.0.1:8000/jogadores?clube=Flamengo&limite=10"
```

**Resposta**: Array de jogadores

---

### GET /jogadores/{atleta_id}
Detalhe de um jogador específico com scouts acumulados

**Parâmetros**:
- `atleta_id` (int, path): ID do atleta

**Exemplo**:
```bash
curl http://127.0.0.1:8000/jogadores/1
```

**Resposta**:
```json
{
  "atleta_id": 1,
  "nome_jogador": "Nome do Jogador",
  "apelido_jogador": "Apelido",
  "clube": "Clube",
  "posicao_nome": "Position",
  "media_pontos": 15.5,
  "max_pontos": 25.0,
  "min_pontos": 5.0,
  "gols_acumulado": 5,
  "assistencias_acumulado": 3,
  "desarmes_acumulado": 10,
  "amarelos_acumulado": 2,
  "vermelhos_acumulado": 0,
  "jogos": [...]
}
```

---

### GET /jogadores/{atleta_id}/rodadas
Últimas rodadas de um jogador

**Parâmetros**:
- `atleta_id` (int, path): ID do atleta
- `limite` (int, padrão 5): Máximo de rodadas

**Exemplo**:
```bash
curl "http://127.0.0.1:8000/jogadores/1/rodadas?limite=10"
```

**Resposta**: Array com rodadas do jogador

---

## 🏆 RANKING

### GET /ranking/rodada
Ranking de pontuação para uma rodada específica

**Parâmetros**:
- `rodada` (int, query): Número da rodada (obrigatório)
- `limite` (int, padrão 50): Máximo de jogadores

**Exemplo**:
```bash
curl "http://127.0.0.1:8000/ranking/rodada?rodada=10&limite=20"
```

**Resposta**: Array com top jogadores da rodada

---

## ⚽ SCOUTS - ATAQUE

### GET /scouts/ataque/top-gols
Top gols da temporada ou de uma rodada

**Parâmetros**:
- `rodada` (int, opcional): Filtrar por rodada
- `limite` (int, padrão 10): Máximo de jogadores

**Exemplo**:
```bash
curl "http://127.0.0.1:8000/scouts/ataque/top-gols?limite=20"
curl "http://127.0.0.1:8000/scouts/ataque/top-gols?rodada=5"
```

**Resposta**: Array com jogadores ordenados por gols
```json
[
  {
    "atleta_id": 1,
    "nome_jogador": "Jogador",
    "G": 8
  }
]
```

---

### GET /scouts/ataque/top-assistencias
Top assistências da temporada ou de uma rodada

**Parâmetros**:
- `rodada` (int, opcional): Filtrar por rodada
- `clube` (string, opcional): Filtrar por clube
- `posicao` (string, opcional): Filtrar por posição
- `limite` (int, padrão 10): Máximo de jogadores

**Exemplo**:
```bash
curl "http://127.0.0.1:8000/scouts/ataque/top-assistencias?rodada=1&limite=10"
curl "http://127.0.0.1:8000/scouts/ataque/top-assistencias?clube=Flamengo&posicao=MEC"
```

**Resposta**: Array com jogadores ordenados por assistências
```json
[
  {
    "atleta_id": 5,
    "nome_jogador": "Playmaker",
    "A": 6
  }
]
```

---

### GET /scouts/ataque/top-finalizacoes-perigosas
Top finalizações perigosas (FD + FT)

**Parâmetros**:
- `rodada` (int, opcional): Filtrar por rodada
- `clube` (string, opcional): Filtrar por clube
- `posicao` (string, opcional): Filtrar por posição
- `limite` (int, padrão 10): Máximo de jogadores

**Exemplo**:
```bash
curl "http://127.0.0.1:8000/scouts/ataque/top-finalizacoes-perigosas?limite=15"
```

**Resposta**: Array com jogadores ordenados por finalizações perigosas
```json
[
  {
    "atleta_id": 3,
    "nome_jogador": "Atacante",
    "finalizacoes_perigosas": 12
  }
]
```

---

## 🛡️ SCOUTS - DEFESA

### GET /scouts/defesa/top-desarmes
Top desarmes da temporada ou de uma rodada

**Parâmetros**:
- `rodada` (int, opcional): Filtrar por rodada
- `limite` (int, padrão 10): Máximo de jogadores

**Exemplo**:
```bash
curl "http://127.0.0.1:8000/scouts/defesa/top-desarmes?limite=15"
curl "http://127.0.0.1:8000/scouts/defesa/top-desarmes?rodada=8"
```

**Resposta**: Array com jogadores ordenados por desarmes
```json
[
  {
    "atleta_id": 10,
    "nome_jogador": "Zagueiro",
    "DS": 25
  }
]
```

---

### GET /scouts/defesa/top-faltas-cometidas
Top faltas cometidas

**Parâmetros**:
- `rodada` (int, opcional): Filtrar por rodada
- `clube` (string, opcional): Filtrar por clube
- `posicao` (string, opcional): Filtrar por posição
- `limite` (int, padrão 10): Máximo de jogadores

**Exemplo**:
```bash
curl "http://127.0.0.1:8000/scouts/defesa/top-faltas-cometidas?rodada=5"
curl "http://127.0.0.1:8000/scouts/defesa/top-faltas-cometidas?clube=Santos&limite=20"
```

**Resposta**: Array com jogadores ordenados por faltas cometidas
```json
[
  {
    "atleta_id": 15,
    "nome_jogador": "Lateral",
    "FC": 8
  }
]
```

---

### GET /scouts/defesa/top-jogos-sem-gol
Top jogos sem gol (apenas defensores: GOL, ZAG, LAT)

**Parâmetros**:
- `rodada` (int, opcional): Filtrar por rodada
- `limite` (int, padrão 10): Máximo de jogadores

**Exemplo**:
```bash
curl "http://127.0.0.1:8000/scouts/defesa/top-jogos-sem-gol?limite=10"
curl "http://127.0.0.1:8000/scouts/defesa/top-jogos-sem-gol?rodada=20"
```

**Resposta**: Array com defensores ordenados por jogos sem gol
```json
[
  {
    "atleta_id": 20,
    "nome_jogador": "Goleiro",
    "posicao_nome": "GOL",
    "SG": 12
  }
]
```

---

## ⚔️ COMPARAÇÃO

### GET /comparacao
Compara dois jogadores lado a lado

**Parâmetros**:
- `id_jogador1` (int, query): ID do primeiro jogador (obrigatório)
- `id_jogador2` (int, query): ID do segundo jogador (obrigatório)

**Exemplo**:
```bash
curl "http://127.0.0.1:8000/comparacao?id_jogador1=1&id_jogador2=2"
```

**Resposta**:
```json
{
  "jogador1": {
    "atleta_id": 1,
    "nome": "Jogador 1",
    "apelido": "Apelido1",
    "clube": "Flamengo",
    "posicao": "MEC",
    "pontuacao_total": 150.5,
    "media_pontuacao": 8.5,
    "gols": 5,
    "assistencias": 3,
    "desarmes": 12,
    "jogos": 18
  },
  "jogador2": {
    "atleta_id": 2,
    "nome": "Jogador 2",
    "apelido": "Apelido2",
    "clube": "Santos",
    "posicao": "ZAG",
    "pontuacao_total": 145.0,
    "media_pontuacao": 8.2,
    "gols": 1,
    "assistencias": 1,
    "desarmes": 25,
    "jogos": 18
  }
}
```

---

## 📊 Códigos de Status

| Código | Significado |
|--------|------------|
| 200 | ✅ Sucesso |
| 400 | ❌ Requisição inválida |
| 404 | ❌ Recurso não encontrado |
| 500 | ❌ Erro interno do servidor |

---

## 🧪 Exemplos de Uso com cURL

### Buscar Top 5 Assistentes da Rodada 1
```bash
curl -X GET "http://127.0.0.1:8000/scouts/ataque/top-assistencias?rodada=1&limite=5"
```

### Comparar Neymar (ID=1) com Vinicius Jr (ID=2)
```bash
curl -X GET "http://127.0.0.1:8000/comparacao?id_jogador1=1&id_jogador2=2"
```

### Ranking Completo da Rodada 10
```bash
curl -X GET "http://127.0.0.1:8000/ranking/rodada?rodada=10&limite=100"
```

### Top Gols do Flamengo
```bash
curl -X GET "http://127.0.0.1:8000/scouts/ataque/top-gols?clube=Flamengo&limite=10"
```

### Jogadores de um Clube Específico
```bash
curl -X GET "http://127.0.0.1:8000/jogadores?clube=Palmeiras&limite=50"
```

---

## 🔗 Campos Comuns de Resposta

### Jogador
- `atleta_id` (int): ID do atleta
- `nome_jogador` (string): Nome completo
- `apelido_jogador` (string): Apelido usado no fantasy
- `clube` (string): Nome do clube
- `posicao_nome` (string): Posição (GOL, LAT, ZAG, MEC, ATA)
- `pontuacao_fantasy` (float): Pontuação da rodada
- `G` (int): Gols
- `A` (int): Assistências
- `FS` (int): Finalizações
- `DS` (int): Desarmes
- `FF` (int): Faltas Sofridas
- `FC` (int): Faltas Cometidas
- `CA` (int): Cartões Amarelos
- `CV` (int): Cartões Vermelhos
- `SG` (int): Jogos Sem Gol

---

## ⚙️ Parâmetros Comuns

### Filtros
- `rodada` (int): 1-38 (Brasileirão tem 38 rodadas)
- `clube` (string): Nome do clube (case-insensitive)
- `posicao` (string): GOL, LAT, ZAG, MEC, ATA

### Paginação
- `limite` (int): Máximo de registros retornados (padrão varia por endpoint)

---

## 🔐 Notas de Segurança

- Todos os endpoints aceitam CORS (em desenvolvimento)
- Em produção, restringir origem CORS
- Sem autenticação no momento (implementar JWT para produção)
- Dados carregados em memória (otimizar com BD para escala)

---

## 📈 Performance

- Endpoints otimizados com groupby do Pandas
- Agregações pré-calculadas quando possível
- Limite de 50 registros para ranking (ajustável)
- Timeout de 10s no Flutter para todas as requisições

---

## 🎓 Para Fins Educacionais

Este documento serve como referência completa para:
- Consumir a API no Flutter
- Testar endpoints com ferramentas como Postman
- Entender a estrutura de dados do Brasileirão
- Aprender sobre análise fantasy de futebol

---

**Versão da API**: 1.1.0
**Última atualização**: 17 de janeiro de 2026
**Status**: ✅ Produção Educacional
