from pathlib import Path
import os
import runpy
import shutil
import subprocess
import sys

import pytest

import src.dados as dados
from src import menu
from src.dados import carregar_dados


@pytest.fixture
def caminho(tmp_path, monkeypatch):
    arquivo = tmp_path / "campeonato.json"
    monkeypatch.setattr(dados, "CAMINHO_DADOS", arquivo)
    return arquivo


def simular_entradas(monkeypatch, entradas):
    respostas = iter(entradas)

    def responder(pergunta):
        resposta = next(respostas)
        if isinstance(resposta, BaseException):
            raise resposta
        return resposta

    monkeypatch.setattr("builtins.input", responder)


def test_todas_opcoes_do_menu_e_reabertura(caminho, monkeypatch, capsys):
    simular_entradas(monkeypatch, [
        "1", "Minas", "1", "Cruzeiro", "2", "3", " minas ",
        "5", "Minas", "Gabriel", "6", "Minas", "7", "Minas", "Gabriel",
        "9", "Minas", "Minas BH", "10", "Minas BH", "Gabriel", "Theo",
        "11", "Minas BH", "Cruzeiro", "12", "13", "1",
        "15", "1", "3", "2", "16", "17", "Minas BH",
        "4", "Minas BH", "8", "Minas BH", "Theo", "0",
    ])
    menu.executar_menu()
    times, partidas = carregar_dados(caminho)
    assert len(times) == 2
    assert times[0]["nome"] == "Minas BH"
    assert times[0]["jogadores"] == []
    assert partidas[0]["time_a"] is times[0]
    assert partidas[0]["sets_a"] == 3
    saida = capsys.readouterr().out
    assert "possui partidas" in saida
    assert "Jogador encontrado: Gabriel" in saida
    assert "100.00%" in saida
    simular_entradas(monkeypatch, ["14", "1", "4", "Minas BH", "0"])
    menu.executar_menu()
    times, partidas = carregar_dados(caminho)
    assert [time["nome"] for time in times] == ["Cruzeiro"]
    assert partidas == []


def test_entradas_invalidas_e_ausentes(caminho, monkeypatch, capsys):
    simular_entradas(monkeypatch, [
        "x", "3", "Ausente", "5", "Ausente", "6",
        "7", "Ausente", "1", "Minas", "6", "Ausente",
        "7", "Minas", "Ausente", "13", "abc", "13", "99",
        "14", "abc", "15", "abc", "15", "1", "3", "3", "0",
    ])
    menu.executar_menu()
    saida = capsys.readouterr().out
    assert "Opção inválida" in saida
    assert "Digite um ID válido" in saida
    assert "Digite apenas números inteiros" in saida
    assert "Partida não encontrada" in saida
    assert carregar_dados(caminho)[1] == []


@pytest.mark.parametrize("interrupcao", [EOFError(), KeyboardInterrupt()])
def test_interrupcao_preserva_cadastros(caminho, monkeypatch, interrupcao, capsys):
    simular_entradas(monkeypatch, ["1", "Minas", "5", interrupcao])
    menu.executar_menu()
    assert carregar_dados(caminho)[0][0]["nome"] == "Minas"
    assert "Entrada encerrada" in capsys.readouterr().out


def test_salvamento_automatico_antes_de_proxima_entrada(caminho, monkeypatch):
    respostas = iter(["1", "Minas", "0"])

    def responder(pergunta):
        resposta = next(respostas)
        if resposta == "0":
            assert carregar_dados(caminho)[0][0]["nome"] == "Minas"
        return resposta

    monkeypatch.setattr("builtins.input", responder)
    menu.executar_menu()


def test_json_corrompido_nao_abre_menu_nem_sobrescreve(caminho, monkeypatch, capsys):
    caminho.write_text("{ inválido", encoding="utf-8")
    antes = caminho.read_bytes()

    def nao_deve_perguntar(pergunta):
        pytest.fail("O menu não deve iniciar com arquivo inválido")

    monkeypatch.setattr("builtins.input", nao_deve_perguntar)
    menu.executar_menu()
    assert caminho.read_bytes() == antes
    assert "arquivo foi preservado" in capsys.readouterr().out


def test_falha_leitura_tratada(caminho, monkeypatch, capsys):
    def falhar():
        raise PermissionError("Arquivo bloqueado")
    monkeypatch.setattr(menu, "carregar_dados", falhar)
    menu.executar_menu()
    assert "Não foi possível carregar" in capsys.readouterr().out
    assert not caminho.exists()


def test_falha_salvar_permite_tentar_novamente(caminho, monkeypatch, capsys):
    salvar_original = menu.salvar_dados
    tentativas = []

    def salvar(times, partidas):
        tentativas.append(1)
        if len(tentativas) <= 2:
            raise PermissionError("Arquivo bloqueado")
        salvar_original(times, partidas)

    monkeypatch.setattr(menu, "salvar_dados", salvar)
    simular_entradas(monkeypatch, ["1", "Minas", "0", "0"])
    menu.executar_menu()
    assert len(tentativas) == 3
    assert carregar_dados(caminho)[0][0]["nome"] == "Minas"
    saida = capsys.readouterr().out
    assert saida.count("Não foi possível salvar") == 2
    assert saida.count("Saindo...") == 1


def test_interrupcao_com_disco_indisponivel(caminho, monkeypatch, capsys):
    def falhar(*args):
        raise OSError("Disco indisponível")
    monkeypatch.setattr(menu, "salvar_dados", falhar)
    simular_entradas(monkeypatch, [EOFError()])
    menu.executar_menu()
    assert "Encerrado sem salvar" in capsys.readouterr().out


def test_entrada_main(caminho, monkeypatch):
    simular_entradas(monkeypatch, ["0"])

    raiz = Path(menu.__file__).resolve().parent.parent

    runpy.run_path(
        str(raiz / "main.py"),
        run_name="__main__"
    )

    assert carregar_dados(caminho) == ([], [])


def test_programa_real_em_subprocesso_de_outra_pasta(tmp_path):
    # Executa uma cópia isolada, preservando os dados do projeto real.
    projeto = tmp_path / "programa"
    projeto.mkdir()

    raiz = Path(menu.__file__).resolve().parent.parent

    shutil.copy2(raiz / "main.py", projeto / "main.py")

    shutil.copytree(
        raiz / "src",
        projeto / "src",
        ignore=shutil.ignore_patterns("__pycache__")
    )

    resultado = subprocess.run(
        [sys.executable, str(projeto / "main.py")],
        input=(
            "1\nMinas\n"
            "1\nCruzeiro\n"
            "11\nMinas\nCruzeiro\n"
            "15\n1\n3\n2\n"
            "16\n0\n"
        ),
        text=True,
        encoding="utf-8",
        capture_output=True,
        cwd=tmp_path,
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        timeout=20
    )

    assert resultado.returncode == 0, resultado.stderr
    assert "CLASSIFICAÇÃO DO CAMPEONATO" in resultado.stdout
    assert not resultado.stderr

    times, partidas = carregar_dados(
        projeto / "data" / "campeonato.json"
    )

    assert len(times) == 2
    assert partidas[0]["sets_a"] == 3
    assert not (tmp_path / "campeonato.json").exists()