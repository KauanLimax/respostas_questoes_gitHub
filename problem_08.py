def f(nums: list[int]) -> list[int]:
    n = len(nums)
    output = [1] * n
    
    prefixo_produto = 1
    for i in range(n):
        output[i] = prefixo_produto
        prefixo_produto *= nums[i]
        
    sufixo_produto = 1
    for i in range(n - 1, -1, -1):
        output[i] *= sufixo_produto
        sufixo_produto *= nums[i]
        
    return output
