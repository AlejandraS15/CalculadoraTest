# Calculadora
# Funcion para sumar 2 parametros
def sumar(a, b):
    resultado = a + b
    return resultado
# Funcion para dividir
def dividir(a, b):
    if b == 0:
        raise ValueError("No se puede dividir pot cero")
    return a / b
#X = 10
#Y = 0
#print(dividir(X,Y))
