def f(lista: list[int]) -> int:
    """
    Retorna a contagem de números pares em uma lista.
    """
    # Cria uma lista apenas com os números pares e retorna o seu tamanho (contagem).
    return len([numero for numero in lista if numero % 2 == 0])

