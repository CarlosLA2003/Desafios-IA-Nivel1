
def encontrar_extremos(lista):
    if not lista: return None
    maximo = minimo = lista[0]
    for num in lista:
        if num > maximo: maximo = num
        if num < minimo: minimo = num
    return maximo, minimo

def calcular_longitud(texto):
    return len(texto)

print(f"Extremos: {encontrar_extremos([10, 5, 8, 20, 1])}")
print(f"Longitud: {calcular_longitud('Carlitos')}")