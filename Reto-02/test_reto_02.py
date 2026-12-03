"""Pruebas públicas del reto 02. No modifiques este archivo."""
from reto_02 import descripcion_dato

def test_ejemplo_1():
    assert descripcion_dato(7) == 'int'

def test_ejemplo_2():
    assert descripcion_dato(3.5) == 'float'

def test_ejemplo_3():
    assert descripcion_dato('hola') == 'str'

def test_ejemplo_4():
    assert descripcion_dato(True) == 'bool'
