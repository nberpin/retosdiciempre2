"""Pruebas públicas del reto 03. No modifiques este archivo."""
from reto_03 import calcular_total

def test_ejemplo_1():
    assert calcular_total(2.5, 4) == 10.0

def test_ejemplo_2():
    assert calcular_total(3.75, 2) == 7.5

def test_ejemplo_3():
    assert calcular_total(0.99, 3) == 2.97
