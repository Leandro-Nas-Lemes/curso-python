"""
Aula 03 - Tipos de dados: int e str

Nesta aula foram estudados strings,
aspas, caracteres de escape e raw strings.
"""

# ============================================================
# INT - NÚMEROS INTEIROS
# ============================================================

# int representa números inteiros.

print(123)
print(56)


# ============================================================
# STRING - TEXTOS
# ============================================================

# str representa textos.
# Strings podem ser escritas utilizando aspas simples ou duplas.

# Aspas simples:
print('leandro')

# Aspas duplas:
print("leandro")


# ============================================================
# CARACTERE DE ESCAPE
# ============================================================

# O caractere "\" é utilizado para criar sequências de escape.

# \" permite utilizar aspas duplas dentro de uma string
# delimitada por aspas duplas.

print("leandro \"lemes\"")


# ============================================================
# RAW STRING - r
# ============================================================

# O "r" antes da string faz com que as sequências de escape
# sejam tratadas literalmente.

print(r"leandro \"lemes\"")


# ============================================================
# UTILIZANDO ASPAS DIFERENTES
# ============================================================

# Uma maneira simples de evitar o uso do caractere de escape
# é utilizar aspas simples e duplas na mesma string.

print('leandro "lemes"')