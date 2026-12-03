"""Pruebas públicas del reto 10. No modifiques este archivo."""
from reto_10 import contar_digitos

def test_ejemplo_1():
    assert contar_digitos(0) == 1

def test_ejemplo_2():
    assert contar_digitos(582) == 3

def test_ejemplo_3():
    assert contar_digitos(100000) == 6

def test_ejemplo_4():
    assert contar_digitos(42) == 2
