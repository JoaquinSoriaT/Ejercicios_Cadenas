
# 1 - Desarrollar una función que reciba una letra y una cadena. Debe retornar las veces que la letra está incluida en el texto.
"""
def encontrar_letra(letra:str,cadena:str)->int:
    contador = 0
    for i in range (len(cadena)):
        if cadena[i] == letra:
            contador += 1
    return contador
cantidad_de_letra = encontrar_letra(letra=a,cadena="banana")

print(f"la cantidad de veces que aparece la letra es= {cantidad_de_letra}")
"""
# 2 - Desarrollar una función que reciba una cadena y dos índices.  Se debe retornar la cadena que va entre las posiciones indicadas por los índices.  Si las posiciones no son válidas se debe informar.
"""
def limites_cadena(cadena:str,desde:int,hasta:int)->str:
    nueva_cadena = ""
    if desde < 0 or hasta >= len(cadena) or desde > hasta:
        return "Error,indices no validos" 
    
    for i in range(len(cadena)):
        if i >= desde and i <= hasta:
            nueva_cadena += cadena[i]
    return nueva_cadena

a = limites_cadena(cadena="neuquen",desde=2,hasta=5)
print(f"la palabra con indices limitantes es= {a}")
"""
# 3 - Desarrollar una función “char_at” que recibe una cadena y un número.   Se debe retornar el caracter en la posición indicada por el número si ésta es válida.   **IMPORTANTE: **Las posiciones de los caracteres en un string van del 0 hasta el 
# <número de caracteres> - 1. 
"""
def char_at(cadena:str,numero:int)->str:
    caracter = ""
    if numero < 0 or len(cadena) <= numero:
        caracter = "Error,no hay tantos indices"
    else:
        for i in range(len(cadena)):
            if i == numero:
                caracter = cadena[i]
    return caracter

a = char_at(cadena="megalodón",numero=8)
print(f"en la posicion ingresada corresponde el caracter= {a}")
"""
# -----------------------------------------------------------------

# 1 - Crear una función que reciba como parámetro una cadena y determine la
# cantidad de vocales que hay de cada una (individualmente). La función
# retornará una matriz indicando en la columna 1 cada vocal, y en la columna 2
# la cantidad
"""
def contar_vocales(cadena: str):
    vocales = ["a", "e", "i", "o", "u"]
    matriz = [["a", 0], ["e", 0], ["i", 0], ["o", 0], ["u", 0]]
    
    for i in range(len(cadena)):
        for j in range(len(vocales)):
            if cadena[i] == vocales[j]:
                matriz[j][1] += 1   
    return matriz

resultado = contar_vocales(cadena="megalodón")
print(f"vocal: {resultado[0][0]} | cantidad: {resultado[0][1]}")
print(f"vocal: {resultado[1][0]} | cantidad: {resultado[1][1]}")
print(f"vocal: {resultado[2][0]} | cantidad: {resultado[2][1]}")
print(f"vocal: {resultado[3][0]} | cantidad: {resultado[3][1]}")
print(f"vocal: {resultado[4][0]} | cantidad: {resultado[4][1]}")
"""
# 2 - Crear una función que reciba una cadena y un caracter. La función deberá
# devolver el índice en el que se encuentre la primera incidencia de dicho
# caracter, o -1 en caso de que no esté
"""
def encontrar_indice(cadena:int,caracter:int)-> int:
    indice = -1
    for i in range(len(cadena)):
        if cadena[i] == caracter and indice == -1:
            indice = i
    return indice

a = encontrar_indice(cadena="anemona",caracter="n")
print(f"se encuentra en el indice= {a}")
"""          

# 3 - Crear una función que reciba como parámetro una cadena y determine si la
# misma es o no un palíndromo. Deberá retornar un valor booleano indicando
# lo sucedido
"""
def palindromo(string:str)->bool:
    valor = False
    string_invertido = ""
    for i in range(len(string) - 1, -1, -1):    
        string_invertido += string[i]
    if string_invertido == string:
        valor = True
    return valor

ejemplo = palindromo(string="neuquen")
print(ejemplo)
"""
# 4 - Crear una función que reciba como parámetro una cadena y suprima los
# caracteres repetidos
"""
def suprimir_repetidos(cadena: str) -> str:
    nueva_cadena = ""
    for i in range(len(cadena)):
        encontrado = False
        for j in range(len(nueva_cadena)):
            if cadena[i] == nueva_cadena[j]:
                encontrado = True
        if encontrado == False:
            nueva_cadena += cadena[i]
    return nueva_cadena

a = suprimir_repetidos("anemona")
print(f"la cadena si no repitera caracteres seria= {a}") 
"""
# 5 - Crear una función que reciba una cadena por parámetro y suprima las
# vocales de la misma.
# Ej: Si recibe como parámetro la cadena “Hola” debe devolver “Hl”.
"""
def eliminar_vocales(cadena:str)->str:
    aux = ""
    for i in range(len(cadena)):
        if cadena[i] != "a" and cadena[i] != "e" and cadena[i] != "i" and cadena[i] != "o" and cadena[i] != "u":
            aux += cadena[i]
    return aux

v = eliminar_vocales(cadena="agamenon")
print(f"si quitamos las vocales la palabra seria= {v}")
"""
# 6 - Crear una función para contar cuántas veces aparece una subcadena dentro
# de una cadena.
# Ej: Si recibe la cadena “El pan del panadero” y la subcadena “pan” deberá
# retornar el valor 2
"""
def contar_subcadena(cadena: str, subcadena: str) -> int:
    cantidad = 0
    for i in range(len(cadena)):
        encontrado = True
        for j in range(len(subcadena)):
            if i + j >= len(cadena) or cadena[i + j] != subcadena[j]:
                encontrado = False
        if encontrado:
            cantidad += 1
    return cantidad

a = contar_subcadena("El pan del panadero", "pan")
print(f"la subcadena aparece= {a} veces")
"""