# src/funcoes_exemplo.py

def somar(a, b):
    """
    Esta função recebe dois números e retorna a soma deles.
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Ambas as entradas devem ser numéricas.")
    return a + b

def subtrair(a, b):
    """
    Esta função recebe dois números e retorna a subtração do primeiro pelo segundo.
    """
    return a - b

def dividir(a, b):
    """
    Esta função recebe dois números e retorna a divisão do primeiro pelo segundo.
    Levanta uma exceção ValueError se o divisor for zero.
    """
    if b == 0:
        raise ValueError("Não é possível dividir por zero.")
    return a / b