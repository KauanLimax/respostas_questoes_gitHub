def f(nums: list[int]) -> tuple[int, int]:
    n = len(nums)
    soma_real = 0
    duplicado = 0
    seen = set()
    
    for num in nums:
        if num in seen:
            duplicado = num
        else:
            seen.add(num)
        
        soma_real += num
        
    soma_esperada = (n * (n + 1)) // 2
    
    # Faltante = Duplicado + (S_esperada - S_real)
    faltante = duplicado + (soma_esperada - soma_real)
    
    return (duplicado, faltante)
