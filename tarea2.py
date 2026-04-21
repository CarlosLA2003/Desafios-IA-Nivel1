def es_palindromo(texto):
    # Convertimos a string por si mandan un número
    cadena = str(texto)
    
    # Convertimos a minúsculas para ignorar mayúsculas/minúsculas
    cadena = cadena.lower()
    
    # Invertimos la cadena usando slicing [::-1]
    cadena_invertida = cadena[::-1]
    
    if cadena == cadena_invertida:
        return True
    else:
        return False

# Prueba rápida
print(es_palindromo("Radar")) # Ahora debería ser True
print(es_palindromo("Hola"))  # False
print(es_palindromo(121))     # True