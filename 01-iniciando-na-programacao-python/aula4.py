"""
Aula 04 - Tipos int e float

Introdução aos tipos de dados numéricos em Python.
"""

# ============================================================
# INT - NÚMEROS INTEIROS
# ============================================================

# int representa números inteiros, positivos ou negativos.

print(11)      # int
print(-11)     # int
print(0)       # int

# Um número inteiro escrito diretamente no código é um
# literal do tipo int.


# ============================================================
# FLOAT - NÚMEROS DE PONTO FLUTUANTE
# ============================================================

# float representa números que possuem casas decimais.
# Podem ser positivos ou negativos.

print(1.1)
print(10.11)
print(0.0)
print(-1.5)


# ============================================================
# TYPE()
# ============================================================

# A função type() mostra o tipo que o Python identificou
# para determinado valor.

print(type('leandro'))  # str
print(type(1))          # int
print(type(1.1))        # float

print(type(-1.1))
print(type(0.0))