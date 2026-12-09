from projeto_final.src.models.enums import StatusMissao
from projeto_final.src.missoes.missao2 import MissaoArmario


def test_missao_armario_bloqueado_sem_pistas():
    missao = MissaoArmario()
    assert missao.status == StatusMissao.DISPONIVEL

    missao.realizar_desafio_armario()
    assert missao.armario_aberto is False


def test_missao_armario_senha_incorreta(monkeypatch):
    missao = MissaoArmario()

    respostas = iter(["C", "B", "A", "999"])
    monkeypatch.setattr("builtins.input", lambda _: next(respostas))

    missao.resolver_charada("Biblioteca")
    missao.resolver_charada("Sala de Matemática")
    missao.resolver_charada("Laboratório de Ciências")
    assert len(missao.pistas_encontradas) == 3

    missao.realizar_desafio_armario()
    assert missao.armario_aberto is False
    assert missao.item_encontrado is False


def test_missao_armario_fluxo_completo_sucesso(monkeypatch):
    missao = MissaoArmario()

    # Resolve as 3 charadas e digita a senha correta ("352")
    respostas = iter(["C", "B", "A", "352"])
    monkeypatch.setattr("builtins.input", lambda _: next(respostas))

    missao.resolver_charada("Biblioteca")
    missao.resolver_charada("Sala de Matemática")
    missao.resolver_charada("Laboratório de Ciências")
    assert len(missao.pistas_encontradas) == 3

    missao.realizar_desafio_armario()
    assert missao.armario_aberto is True
    assert missao.item_encontrado is True
    assert missao.item_armario == "Chave dourada antiga"