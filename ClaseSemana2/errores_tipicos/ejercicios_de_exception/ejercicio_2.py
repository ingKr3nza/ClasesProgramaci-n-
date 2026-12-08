print("=== SECCIÓN 3: Patron de Entrada Defensiva con Bucles ===")

def solicitar_edad_valida():
    """
    Solicita repetidamente al usuario su edad hasta que ingrese un entero positivo válido.
    """
    while True:
        try:
            # Simulación de lectura de datos de entrada
            entrada = input("Ingrese su edad (número entero positivo): ")
            edad = int(entrada)
            if edad <= 18 or edad >= 100:
                print("[VALIDACIÓN] Debe ser mayor de edad o debe estar menos cercano a la muerte")
                continue
            return edad
        except ValueError:
            print("[ERROR] Entrada no válida. Por favor, ingrese un número entero (ej. 18).")

# Descomentar para probar de forma interactiva en la terminal:
edad_confirmada = solicitar_edad_valida()
print(f"Edad validada con éxito: {edad_confirmada}")