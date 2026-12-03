"""Pruebas públicas del reto 05. No modifiques este archivo."""
from reto_05 import limpiar_nombre

def test_ejemplo_1():
    assert limpiar_nombre(' Ana ') == 'ANA'

def test_ejemplo_2():
    assert limpiar_nombre('python') == 'PYTHON'

def test_ejemplo_3():
    assert limpiar_nombre('  Luis  ') == 'LUIS'
