def validar_numero_rango(
    min: int, max: int,
    mensaje: str, mensaje_error: str
) -> int:
    """
    Descripción: Valida que el número ingresado esté dentro del rango indicado.
    Parámetros:
        min: Valor mínimo aceptado.
        max: Valor máximo aceptado.
        mensaje: Mensaje que se muestra al pedir el número.
        mensaje_error: Mensaje que se muestra si el número no es válido.
    Retorno: Número validado dentro del rango.
    """
    opcion = input(mensaje)
    while validar_que_sea_numero(opcion) == False or int(opcion) < min or int(opcion) > max:
        opcion = input(mensaje_error)
    return int(float(opcion))
    # primero castea a float para que no rompa si lo ingresa como opcion y despues lo convierte a int
    # ya que validar_que_sea_numero permite floats y la opcion del menu necesita entero


def validar_cadena(mensaje: str, mensaje_error: str) -> str:
    """
    Descripción: Valida que la cadena ingresada no esté vacía.
    Parámetros:
        mensaje: Mensaje que se muestra al pedir la cadena.
        mensaje_error: Mensaje que se muestra si la cadena está vacía.
    Retorno: Cadena validada no vacía.
    """
    cadena = input(mensaje)
    while len(cadena) == 0:
        cadena = input(mensaje_error)
    return cadena


def validar_numero_mayor(
    marca: float, mensaje: str, mensaje_error: str
) -> float:
    """
    Descripción: Valida que el número ingresado sea mayor a la marca indicada.
    Parámetros:
        marca: Valor mínimo exclusivo aceptado.
        mensaje: Mensaje que se muestra al pedir el número.
        mensaje_error: Mensaje que se muestra si el número no es válido.
    Retorno: Número flotante validado mayor a la marca.
    """
    opcion = input(mensaje)
    while validar_que_sea_numero(opcion) == False or float(opcion) < marca:
        opcion = input(mensaje_error)
    return float(opcion)


def validar_opciones(
    opciones_validas: list, mensaje: str, mensaje_error: str
) -> str:
    """
    Descripción: Valida que la opción ingresada sea una de las opciones válidas.
    Parámetros:
        opciones_validas: Lista de opciones aceptadas.
        mensaje: Mensaje que se muestra al pedir la opción.
        mensaje_error: Mensaje que se muestra si la opción no es válida.
    Retorno: Opción validada con la primera letra en mayúscula.
    """
    opcion = input(mensaje)
    encontrado = False
    while encontrado == False:
        for i in range(len(opciones_validas)):
            if opcion.capitalize() == opciones_validas[i]:
                encontrado = True
                break
        if encontrado == False:
            opcion = input(mensaje_error)
    return opcion.capitalize()


def validar_que_sea_numero(cadena: str) -> bool:
    """
    Descripción: Valida que todos los caracteres de la cadena
    sean dígitos o punto decimal.
    Parámetros:
        cadena: Cadena a validar.
    Retorno: True si la cadena es un número,
    False si contiene caracteres no numéricos.
    """
    valido = True
    for i in range(len(cadena)):
        if (cadena[i] != "1" and
            cadena[i] != "2" and
            cadena[i] != "3" and
            cadena[i] != "4" and
            cadena[i] != "5" and
            cadena[i] != "6" and
            cadena[i] != "7" and
            cadena[i] != "8" and
            cadena[i] != "9" and
            cadena[i] != "0" and
            cadena[i] != "."):
            valido = False
            break
    return valido


