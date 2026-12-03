"""Pruebas públicas del reto 01. No modifiques este archivo."""
from reto_01 import bienvenida

def test_ejemplo_1():
    assert bienvenida('Ana') == 'Hola, Ana!'

def test_ejemplo_2():
    assert bienvenida('Luis') == 'Hola, Luis!'

def test_ejemplo_3():
    assert bienvenida('Python') == 'Hola, Python!'
