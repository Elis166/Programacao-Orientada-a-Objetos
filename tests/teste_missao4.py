import projeto_final.src.missoes.missao4 as m4


def test_sobrevivencia_persistencia_e_nivel(tmp_path, monkeypatch):
    arquivo_save = tmp_path / "progresso_test.json"
    monkeypatch.setattr(m4, "ARQUIVO_SALVAMENTO", str(arquivo_save))

    p = m4.Personagem("Alestir", "Guerreiro")
    p.xp = 60
    m4.verificar_nivel(p)
    assert p.nivel == 2
    assert p.hp_maximo == 138  # 130 + 8

    p.salvar()
    carregado = m4.Personagem.carregar()
    assert carregado is not None
    assert carregado.nome == "Alestir"
    assert carregado.nivel == 2