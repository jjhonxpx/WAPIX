import pytest
from servicos.conversor import converter_vba_para_python

def test_converter_funcao():
    vba = "Function Soma(a As Integer, b As Integer) As Integer\n    Soma = a + b\nEnd Function"
    py = converter_vba_para_python(vba)
    assert "def Soma(a As Integer, b As Integer):" in py

def test_converter_sub():
    vba = "Sub Ola()\n    MsgBox \"Oi\"\nEnd Sub"
    py = converter_vba_para_python(vba)
    assert "def Ola():" in py
    assert "print(\"Oi\")" in py

def test_converter_loop():
    vba = "For i = 1 To 5\n    MsgBox i\nNext i"
    py = converter_vba_para_python(vba)
    assert "for i in range(1, 6):" in py
    assert "print(i)" in py

def test_converter_dim():
    vba = "Dim total As Double"
    py = converter_vba_para_python(vba)
    assert "total = None" in py
