# testes_gerados/test_funcoes_exemplo.py

import pytest
from src.funcoes_exemplo import somar, subtrair, dividir

def test_somar_sucesso():
    """Testa a soma de dois números positivos."""
    assert somar(5, 3) == 8

def test_somar_com_nao_numerico():
    """Testa a soma com uma entrada não numérica, esperando um TypeError."""
    with pytest.raises(TypeError):
        somar(10, "a")

def test_subtrair_sucesso():
    """Testa a subtração padrão."""
    assert subtrair(10, 4) == 6

def test_subtrair_resultado_negativo():
    """Testa a subtração resultando em um número negativo."""
    assert subtrair(4, 10) == -6

def test_dividir_sucesso():
    """Testa a divisão padrão."""
    assert dividir(10, 2) == 5

def test_dividir_por_zero_levanta_excecao():
    """Testa a divisão por zero, esperando um ValueError."""
    with pytest.raises(ValueError):
        dividir(10, 0)