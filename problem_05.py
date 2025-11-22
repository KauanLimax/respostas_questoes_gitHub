def f(x: list, y: list) -> list:
    # Cria pares alternados usando zip e desempacota cada par na lista final
    return [item for par in zip(x, y) for item in par]
