def f(nums: list[int], alvo: int) -> tuple[int, int]:
    complementos = {}

    for i, x in enumerate(nums):
        complemento = alvo - x

        if complemento in complementos:
            return (complementos[complemento], i)
        
        complementos[x] = i