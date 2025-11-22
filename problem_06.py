import re

def f(x: int = 100) -> list[str]:
    def encontrar_combinacoes(index: int, expressao_atual: str, resultados: list):
        if index > 9:
            expressao_para_eval = "+" + expressao_atual
            
            partes = re.split(r'([\+\-])', expressao_para_eval)
            partes = partes[1:]
            
            valores = []
            
            for i in range(0, len(partes), 2):
                operador = partes[i]
                valor = int(partes[i+1])
                
                if operador == '+':
                    valores.append(valor)
                elif operador == '-':
                    valores.append(-valor)

            soma = sum(valores)
            
            if soma == x:
                resultados.append(f"{expressao_atual}=={x}")
            
            return

        d = str(index)
        
    
        encontrar_combinacoes(index + 1, expressao_atual + "+" + d, resultados)
        
    
        encontrar_combinacoes(index + 1, expressao_atual + "-" + d, resultados)

        
        expressao_sem_ultimo_digito = expressao_atual[:-1] 
        ultimo_digito = expressao_atual[-1]
        expressao_junta = expressao_sem_ultimo_digito + ultimo_digito + d
        
        encontrar_combinacoes(index + 1, expressao_junta, resultados)
        
    solucoes = []
    encontrar_combinacoes(2, "1", solucoes)
    
    return solucoes
