"""Pruebas públicas del reto 08. No modifiques este archivo."""
from reto_08 import clasificar_nota

def test_ejemplo_1():
    assert clasificar_nota(4.5) == 'SUSPENSO'

def test_ejemplo_2():
    assert clasificar_nota(5) == 'APROBADO'

def test_ejemplo_3():
    assert clasificar_nota(7.5) == 'NOTABLE'

def test_ejemplo_4():
    assert clasificar_nota(9) == 'SOBRESALIENTE'
