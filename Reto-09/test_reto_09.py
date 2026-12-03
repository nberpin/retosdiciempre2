"""Pruebas públicas del reto 09. No modifiques este archivo."""
from reto_09 import sumar_pares

def test_ejemplo_1():
    assert sumar_pares(10) == 30

def test_ejemplo_2():
    assert sumar_pares(2) == 2

def test_ejemplo_3():
    assert sumar_pares(1) == 0

def test_ejemplo_4():
    assert sumar_pares(20) == 110
