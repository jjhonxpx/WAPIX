import re

def converter_vba_para_python(codigo: str, linguagem_destino: str = "Python", manter_comentarios: bool = True) -> str:
    """
    Conversão simples de VBA para Python usando regex e substituições.
    """
    codigo_python = codigo

    # Comentários VBA -> Python
    if manter_comentarios:
        codigo_python = re.sub(r"'\s?(.*)", r"# \1", codigo_python)

    # Funções VBA -> def em Python
    codigo_python = re.sub(
        r"Function\s+(\w+)\((.*?)\)\s+As\s+\w+",
        lambda m: f"def {m.group(1)}({m.group(2)}):",
        codigo_python
    )
    codigo_python = codigo_python.replace("End Function", "")

    # Subs VBA -> def em Python
    codigo_python = re.sub(
        r"Sub\s+(\w+)\((.*?)\)",
        lambda m: f"def {m.group(1)}({m.group(2)}):",
        codigo_python
    )
    codigo_python = codigo_python.replace("End Sub", "")

    # Loops For i = 1 To 10 -> for i in range(1, 11):
    codigo_python = re.sub(
        r"For\s+(\w+)\s*=\s*(\d+)\s+To\s+(\d+)",
        lambda m: f"for {m.group(1)} in range({m.group(2)}, {int(m.group(3)) + 1}):",
        codigo_python
    )
    codigo_python = codigo_python.replace("Next", "")

    # MsgBox -> print
    codigo_python = re.sub(r"MsgBox\s+(.*)", r"print(\1)", codigo_python)

    # Declaração Dim -> atribuição simples
    codigo_python = re.sub(r"Dim\s+(\w+)\s+As\s+\w+", r"\1 = None", codigo_python)

    return codigo_python.strip()
