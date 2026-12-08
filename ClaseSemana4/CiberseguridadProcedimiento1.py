print("1- Sanitización de entradas")

def registrar_usuario(nombre: str, correo: str) -> dict:

    #1/ Limpiar campos
    nombre_limpio = nombre.strip()
    correo_limpio = correo.strip().lower()

    #2/ Lista negra de caracteres peligrosos

    lista_negra = [ ";", "'", "<", ">", "&"]

    for caracter in lista_negra:
        if caracter in nombre_limpio or caracter in correo_limpio:
            raise ValueError(f"⚠️[ALERTA DE SEGURIDAD]: ENTRADA RECHAZADA, CARACTER NO PERMITIDO DETECTADO {caracter}")

    #3/ Validacion del correo

    if "@" not in correo_limpio or ".com" not in correo_limpio:
        raise ValueError(f"⚠️[ALERTA ERROR DE VALIDACION]: ESTRUCTURA DE CORREO ELECTRÓNICO NO VALIDA")

    print(f"✅ Usuario sanitizado y aceptado: {nombre_limpio} ({correo_limpio})")
    return {"usuario": nombre_limpio, "correo": correo_limpio}

try: 
    registrar_usuario("Carlos Jose", "carlos@email.com")
    registrar_usuario("ADMIN & CONTROL;", "admin@mail.com")
    registrar_usuario("Juana Maria", "junacom")
except ValueError as error:
    print(f"🔺 {error} ")