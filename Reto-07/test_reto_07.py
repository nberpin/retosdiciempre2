"""Pruebas públicas del reto 07. No modifiques este archivo."""
from reto_07 import resumen_lista

def test_ejemplo_1():
    assert resumen_lista([3, 8, 12]) == '3-12'

def test_ejemplo_2():
    assert resumen_lista(['a', 'b', 'c']) == 'a-c'

def test_ejemplo_3():
    assert resumen_lista([10, 20]) == '10-20'
