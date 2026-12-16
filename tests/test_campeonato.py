from copy import deepcopy

import pytest

from src.classificacao import calcular_pontos, gerar_classificacao, ordenar_classificacao, exibir_classificacao
from src.estatisticas import calcular_estatisticas, exibir_estatisticas
from src.partidas import cadastrar_partida, registrar_resultado, remover_partida


@pytest.mark.parametrize("a,b,esperado", [
    (3, 0, (3, 0)), (3, 1, (3, 0)), (3, 2, (2, 1)),
    (0, 3, (0, 3)), (1, 3, (0, 3)), (2, 3, (1, 2)),
])
def test_pontos_nos_seis_resultados(a, b, esperado):
    assert calcular_pontos(a, b) == esperado


@pytest.mark.parametrize("a,b", [(3, 3), (0, 0), (-1, 3), (3.0, 2), (True, 3)])
def test_pontos_rejeitam_resultado_invalido(a, b):
    with pytest.raises(ValueError, match="Placar inválido"):
        calcular_pontos(a, b)


@pytest.fixture
def campeonato():
    times = [{"nome": "Minas", "jogadores": [{"nome": "Gabriel"}]},
            {"nome": "Cruzeiro", "jogadores": []},
            {"nome": "Sesi", "jogadores": []}]
    partidas = []
    cadastrar_partida(times, partidas, "Minas", "Cruzeiro")
    cadastrar_partida(times, partidas, "Minas", "Sesi")
    cadastrar_partida(times, partidas, "Cruzeiro", "Sesi")
    registrar_resultado(partidas, 1, 3, 2)
    registrar_resultado(partidas, 2, 0, 3)
    return times, partidas


def test_classificacao_ordenada_e_agregada_sem_mutacao(campeonato):
    times, partidas = campeonato
    antes = deepcopy((times, partidas))
    tabela = gerar_classificacao(times, partidas)
    assert [time["nome"] for time in tabela] == ["Sesi", "Minas", "Cruzeiro"]
    assert tabela[1] == {"nome": "Minas", "pontos": 2, "jogos": 2,
                        "vitorias": 1, "derrotas": 1,
                        "sets_vencidos": 3, "sets_perdidos": 5}
    assert sum(time["pontos"] for time in tabela) == 6
    assert sum(time["vitorias"] for time in tabela) == 2
    assert sum(time["derrotas"] for time in tabela) == 2
    assert sum(time["jogos"] for time in tabela) == 4
    assert sum(time["sets_vencidos"] for time in tabela) == sum(time["sets_perdidos"] for time in tabela)
    assert gerar_classificacao(times, partidas) == tabela
    assert (times, partidas) == antes


def test_corrigir_e_remover_recalcula_sem_acumular(campeonato):
    times, partidas = campeonato
    registrar_resultado(partidas, 1, 0, 3)
    minas = calcular_estatisticas(times, partidas, "Minas")
    assert minas["pontos"] == 0
    assert minas["jogos"] == 2
    assert minas["derrotas"] == 2
    remover_partida(partidas, 2)
    minas = calcular_estatisticas(times, partidas, "Minas")
    assert minas["jogos"] == 1
    assert minas["sets_perdidos"] == 3


def test_desempates_pontos_vitorias_saldo_nome():
    def linha(nome, pontos, vitorias, vencidos, perdidos):
        return {"nome": nome, "pontos": pontos, "vitorias": vitorias,
                "sets_vencidos": vencidos, "sets_perdidos": perdidos}
    tabela = [linha("Zeta", 4, 2, 6, 5), linha("alfa", 4, 2, 6, 5),
            linha("Mais saldo", 4, 2, 6, 1), linha("Menos vitórias", 4, 1, 9, 1),
            linha("Mais pontos", 5, 1, 3, 5)]
    antes = deepcopy(tabela)
    assert [time["nome"] for time in ordenar_classificacao(tabela)] == [
        "Mais pontos", "Mais saldo", "alfa", "Zeta", "Menos vitórias"]
    assert tabela == antes


def test_estatisticas_com_partidas(campeonato, capsys):
    times, partidas = campeonato
    dados = calcular_estatisticas(times, partidas, " minas ")
    assert dados["jogadores"] == 1
    assert dados["saldo_sets"] == -2
    assert dados["aproveitamento"] == 50
    exibir_estatisticas(times, partidas, "Minas")
    saida = capsys.readouterr().out
    assert "Saldo de sets: -2" in saida
    assert "50.00%" in saida
    assert "Partidas: 2" in saida


def test_sem_jogos_e_time_ausente(campeonato, capsys):
    times, _ = campeonato
    dados = calcular_estatisticas(times, [], "Minas")
    assert dados["jogos"] == dados["aproveitamento"] == dados["saldo_sets"] == 0
    assert gerar_classificacao([], []) == []
    assert calcular_estatisticas(times, [], "Ausente") is None
    exibir_estatisticas(times, [], "Ausente")
    exibir_classificacao([], [])
    assert "Time não encontrado" in capsys.readouterr().out


def test_exibicao_classificacao(campeonato, capsys):
    times, partidas = campeonato
    exibir_classificacao(times, partidas)
    saida = capsys.readouterr().out
    assert "CLASSIFICAÇÃO" in saida
    assert saida.index("Sesi") < saida.index("Minas") < saida.index("Cruzeiro")
