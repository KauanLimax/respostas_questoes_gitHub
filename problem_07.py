import numpy as np

def f(x: list[float], y: list[float]) -> list[float]:
    X = np.array(x, dtype=float)
    Y = np.array(y, dtype=float)
    n = len(X)
    
    x_media = np.mean(X)
    y_media = np.mean(Y)
    
    numerador = n * np.sum(X * Y) - np.sum(X) * np.sum(Y)
    denominador = n * np.sum(X**2) - (np.sum(X))**2
    
    if denominador == 0:
        return [y_media, np.nan]
        
    m = numerador / denominador
    
    b = y_media - m * x_media
    
    return [round(b, 10), round(m, 10)]