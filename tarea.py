def eliminar_duplicados(lista):
    vistos = set()
    unicos = []
    for elemento in lista:
        if elemento not in vistos:
            vistos.add(elemento)
            unicos.append(elemento)
    return unicos

# Datos de prueba
mi_lista = [1, 5, 2, 5, 3, 1, 4, 2]
print(f"Original: {mi_lista}")
print(f"Sin duplicados: {eliminar_duplicados(mi_lista)}")

# Caso 1: Lista vacía
lista_vacia = []
print(f"Original: {lista_vacia}")
print(f"Sin duplicados: {eliminar_duplicados(lista_vacia)}")

# Caso 2: Todos los elementos iguales
lista_iguales = [1, 1, 1, 1]
print(f"Original: {lista_iguales}")
print(f"Sin duplicados: {eliminar_duplicados(lista_iguales)}")

# Caso 3: Lista con elementos mixtos y duplicados
lista_mixta = ['a', 'b', 'a', 'c', 'b', 'd']
print(f"Original: {lista_mixta}")
print(f"Sin duplicados: {eliminar_duplicados(lista_mixta)}")