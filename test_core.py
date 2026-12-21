from block_blast.core import GAME_FILE, main


def test_archivo_principal_existe() -> None:
    assert GAME_FILE.is_file()


def test_punto_de_entrada_es_callable() -> None:
    assert callable(main)
