from validaciones import validar_numero_rango, validar_cadena
from funciones_logicas import *
from lista_pokemones import regiones_validas


def ejecutar_menu() -> None:
    """
    Descripción: Ejecuta el menú principal de la aplicación.
    Controla el flujo del programa y llama a las funciones
    correspondientes según la opción seleccionada por el usuario.
    """
    flag = True
    importado = False
    while flag == True:
        mostrar_menu()
        opcion = validar_numero_rango(
            1, 9,
            "Ingresa una opcion de menu(1/9): ",
            "Error, Ingresa una opcion valida del menu(1/9): "
        )
        if opcion == 1:
            if importado == True:
                cartel("La lista ya esta importada")
            else:
                lista_pokemon = importar_pokemones()
                importado = True
                cartel("Lista importada con exito")
        elif opcion == 9:
            cartel("Hasta luego")
            flag = False
        elif importado == True:
            if opcion == 2:
                cartel("Lista de Pokemones")
                mostrar_lista_pokemon(lista_pokemon)
            elif opcion == 3:
                cartel("Agregar Pokemon")
                agregar_pokemon(lista_pokemon, regiones_validas)
                cartel("Pokemon agregado con exito")
            elif opcion == 4:
                cartel("Eliminar Pokemon")
                eliminar_pokemon(
                    lista_pokemon,
                    "Pokemon borrado",
                    "Error, pokemon no encontrado"
                )
            elif opcion == 5:
                cartel("Pokemones ordenados alfabeticamente")
                ordenar_lista_mayor(lista_pokemon, 0)
                mostrar_lista_pokemon(lista_pokemon)
            elif opcion == 6:
                cartel("Pokemon mas pesado de tipo agua")
                mostrar_mas_pesado_tipo_agua(lista_pokemon)
            elif opcion == 7:
                cartel("Pokemon con mas fuerza de ataque")
                pokemon_fuerte = buscar_mayor(lista_pokemon, 5)
                mostrar_pokemon(pokemon_fuerte)
            else:
                cartel("Ver Pokemon de una region")
                mostrar_pokemones_por_region(lista_pokemon)
        else:
            cartel("Error, lista de Pokemones no importada")


def mostrar_menu() -> None:
    """
    Descripción: Muestra los prints del menu principal.
    """
    print("1 - Importar archivos")
    print("2 - Mostrar lista de Pokemones")
    print("3 - Agregar Pokemon")
    print("4 - Eliminar Pokemon")
    print("5 - Ordenar Pokemones alfabeticamente")
    print("6 - Ver Pokemon mas pesado de tipo agua")
    print("7 - Ver Pokemon con mas fuerza de ataque")
    print("8 - Ver Pokemones de una region")
    print("9 - Salir")


def mostrar_pokemon(pokemon: list) -> None:
    """
    Descripción: Muestra los datos de un pokemon.
    Parámetros: pokemon: Lista con los datos del pokemon.
    """
    print(f"NOMBRE = {pokemon[0]}")
    print(f"TIPO = {pokemon[1]}")
    print(f"ALTURA = {pokemon[2]}")
    print(f"PESO = {pokemon[3]}")
    print(f"NIVEL = {pokemon[4]}")
    print(f"FUERZA DE ATAQUE = {pokemon[5]}")
    print(f"REGION = {pokemon[6]}")
    print("-----------------------------")


def cartel(mensaje: str) -> None:
    """
    Descripción: Muestra un mensaje con separadores para mayor visibilidad.
    Parámetros:
        mensaje: Mensaje a mostrar.
    """
    print("-----------------------------")
    print(mensaje)
    print("-----------------------------")


def mostrar_lista_pokemon(lista: list) -> None:
    """
    Descripción: Recorre una lista y muestra todos los pokemones en ella.
    Parámetros: lista: Lista de pokemones.
    """
    for i in range(len(lista)):
        mostrar_pokemon(lista[i])


def mostrar_mas_pesado_tipo_agua(lista: list) -> None:
    """
    Descripción: Encuentra, valida y muestra el pokemon
    mas pesado del tipo agua.
    Parámetros: lista: Lista de pokemones.
    """
    lista_agua = encontrar_cadena(
        lista, "Agua", 1,
        "Error, no hay pokemones de agua"
    )
    if len(lista_agua) > 0:
        pokemon_pesado = buscar_mayor(lista_agua, 3)
        mostrar_pokemon(pokemon_pesado)


def mostrar_pokemones_por_region(lista: list) -> None:
    """
    Descripción: Pide una region al usuario y muestra los
    pokemones pertenecientes a ella.
    Parámetros: lista: Lista de pokemones.
    """
    encontrado = False
    while encontrado == False:
        region = validar_cadena(
            "Ingresa una region = ",
            "Error, ingresa una region valida = "
        )
        pokemones_de_region = encontrar_cadena(
            lista, region, 6,
            "Error, no encontrado en la lista"
        )
        if len(pokemones_de_region) > 0:
            encontrado = True
            mostrar_lista_pokemon(pokemones_de_region)

