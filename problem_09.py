def f(prices: list[int]) -> int:
    if not prices or len(prices) < 2:
        return 0
    
    lucro_maximo = 0
    preco_minimo = prices[0]
    
    for preco_atual in prices[1:]:
        lucro_potencial = preco_atual - preco_minimo
        
        if lucro_potencial > lucro_maximo:
            lucro_maximo = lucro_potencial
            
        if preco_atual < preco_minimo:
            preco_minimo = preco_atual
            
    return lucro_maximo
