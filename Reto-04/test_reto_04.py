"""Pruebas públicas del reto 04. No modifiques este archivo."""
from reto_04 import convertir_a_entero

def test_ejemplo_1():
    assert convertir_a_entero('12') == 24

def test_ejemplo_2():
    assert convertir_a_entero('0') == 0

def test_ejemplo_3():
    assert convertir_a_entero('-5') == -10
