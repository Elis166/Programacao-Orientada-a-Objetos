from projeto_final.src.models.classes import Mago, Guerreiro, Arqueiro
from projeto_final.src.models.estudante import Estudante


def test_modelos_mago():
    est = Estudante(1, "Ana", "ana@email.com", "POO-2026")
    mago = Mago(1, "Merlin", est)
    assert mago.classe_nome == "Mago"
    assert mago.poder_magico == 30
    assert mago.hp_atual == mago.hp_max


def test_modelos_guerreiro_e_arqueiro():
    est = Estudante(2, "Carlos", "carlos@email.com", "POO-2026")
    guerreiro = Guerreiro(2, "Arthur", est)
    arqueiro = Arqueiro(3, "Legolas", est)

    assert guerreiro.classe_nome == "Guerreiro"
    assert guerreiro.hp_atual == guerreiro.hp_max

    assert arqueiro.classe_nome == "Arqueiro"
    assert arqueiro.hp_atual == arqueiro.hp_max