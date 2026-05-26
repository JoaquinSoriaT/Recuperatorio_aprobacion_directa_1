from validaciones import validar_cadena, validar_numero_mayor, validar_opciones


def importar_pokemones() -> list:
    """
    Descripción: Importa la lista de Pokemones del archivo lista_pokemones.py.
    Retorno: Lista bidimensional de Pokemones.
    """
    from lista_pokemones import lista_pokemon
    return lista_pokemon


def agregar_pokemon(lista: list, regiones_validas: list) -> None:
    """
    Descripción: Solicita los datos de un nuevo pokémon al usuario
    y lo agrega a la lista.
    Parámetros:
        lista: Lista bidimensional donde se agregará el nuevo pokémon.
        regiones_validas: Lista de regiones aceptadas.
    Retorno: None.
    """
    nombre = validar_cadena(
        "Nombre = ",
        "Error, Ingresa un nombre valido = "
    ).capitalize()
    tipo = validar_cadena(
        "Tipo = ",
        "Error, Ingresa un tipo valido = "
    ).capitalize()
    altura = validar_numero_mayor(
        0, "Altura = ",
        "Error, Ingresa una altura valida = "
    )
    peso = validar_numero_mayor(
        0, "Peso = ",
        "Error, Ingresa un peso valido = "
    )
    nivel = validar_numero_mayor(
        0, "Nivel = ",
        "Error, Ingresa un nivel valido = "
    )
    fuerza = validar_numero_mayor(
        0, "Fuerza de ataque = ",
        "Error, Ingresa una fuerza de ataque valida = "
    )
    region = validar_opciones(
        regiones_validas,
        "Region = ",
        "Error, ingresa una region valida = "
    )
    nuevo_pokemon = [nombre, tipo, altura, peso, nivel, fuerza, region]
    lista.append(nuevo_pokemon)


def eliminar_pokemon(lista: list, mensaje: str, mensaje_error: str) -> None:
    """
    Descripción: Elimina un pokémon de la lista según el nombre
    ingresado por el usuario.
    Parámetros:
        lista: Lista bidimensional de pokemones.
        mensaje: Mensaje a mostrar si se elimina con éxito.
        mensaje_error: Mensaje a mostrar si no se encuentra el pokémon.
    Retorno: None.
    """
    encontrado = False
    nombre_borrar = validar_cadena(
        "Ingresa el nombre del pokemon que quieres borrar = ",
        "Error, ingresa el nombre del pokemon que quieres borrar = "
    )
    for i in range(len(lista)):
        if lista[i][0] == nombre_borrar.capitalize():
            encontrado = True
            lista.pop(i)
            print("-----------------------------")
            print(mensaje)
            print("-----------------------------")
            break
    if encontrado == False:
        print("-----------------------------")
        print(mensaje_error)
        print("-----------------------------")


def ordenar_lista_mayor(lista: list, indice: int) -> None:
    """
    Descripción: Ordena la lista de mayor a menor.
    Parámetros:
        lista: Lista bidimensional a ordenar.
        indice: Índice del atributo a comparar.
    """
    for i in range(len(lista) - 1):
        for j in range(i + 1, len(lista)):
            if lista[j][indice] > lista[i][indice]:
                aux = lista[i]
                lista[i] = lista[j]
                lista[j] = aux


def buscar_mayor(lista: list, indice: int) -> list:
    """
    Descripción: Busca y retorna el elemento con el valor más alto
    en el índice indicado.
    Parámetros:
        lista: Lista bidimensional.
        indice: Índice del atributo a comparar.
    Retorno: Lista con los datos del elemento con el valor más alto.
    """
    mayor = lista[0]
    for i in range(1, len(lista)):
        if lista[i][indice] > mayor[indice]:
            mayor = lista[i]
    return mayor


def encontrar_cadena(
    lista: list, cadena: str,
    indice: int, mensaje_error: str
) -> list:
    """
    Descripción: Busca y retorna todos los elementos de la lista
    que coincidan con la cadena en el índice indicado.
    Parámetros:
        lista: Lista bidimensional a filtrar.
        cadena: Valor a buscar.
        indice: Índice del atributo a comparar.
        mensaje_error: Mensaje a mostrar si no se encuentran resultados.
    Retorno: Lista con los elementos que coinciden con la cadena.
    """
    encontrado = []
    for i in range(len(lista)):
        if lista[i][indice] == cadena.capitalize():
            encontrado.append(lista[i])
    if len(encontrado) == 0:
        print("-----------------------------")
        print(mensaje_error)
        print("-----------------------------")
    return encontrado
