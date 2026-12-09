from projeto_final.src.missoes.missao3 import Aventureiro, Jogo as JogoEldoria


def test_eldoria_opcao_invalida_nao_perde_vida(monkeypatch):
    jogo = JogoEldoria()
    jogo.jogador = Aventureiro("Elis")

    entradas = iter(["X", "1", "A"])
    monkeypatch.setattr("builtins.input", lambda _: next(entradas))

    acertou = jogo.perguntar("Pergunta?", ["A) 1", "B) 2", "C) 3"], "A", "Ok", "Erro")
    assert acertou is True
    assert jogo.jogador.vidas == 3


def test_eldoria_resposta_errada_perde_vida(monkeypatch):
    jogo = JogoEldoria()
    jogo.jogador = Aventureiro("Elis")

    entradas = iter(["B"])
    monkeypatch.setattr("builtins.input", lambda _: next(entradas))

    acertou = jogo.perguntar("Pergunta?", ["A) 1", "B) 2", "C) 3"], "A", "Ok", "Erro")
    assert acertou is False
    assert jogo.jogador.vidas == 2