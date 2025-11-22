def f(lista: list[tuple[int, str]], busca: int) -> str | None:
    # Retorna o primeiro 'nome' encontrado onde 'numero' é igual a 'busca'.
    # Retorna 'None' se não for encontrado (embora os testes garantam que será).
    return next((nome for numero, nome in lista if numero == busca), None)
