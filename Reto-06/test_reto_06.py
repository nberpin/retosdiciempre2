"""Pruebas públicas del reto 06. No modifiques este archivo."""
from reto_06 import puede_acceder

def test_ejemplo_1():
    assert puede_acceder(20, True) == True

def test_ejemplo_2():
    assert puede_acceder(17, True) == False

def test_ejemplo_3():
    assert puede_acceder(20, False) == False
