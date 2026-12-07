# Nombre: Yinneth Paola Peña Fonseca
# Grupo: 213022_858
# Programa: Ingeniería de sistemas
# Código fuente: Autoría propia


sesion_cliente = {
    "ID Cliente": [],
    "Duración": [],
    "Número de clics": [],
    "Compromiso": []
}

def recolectar_datos():

    """ Recolecta la información de la sesión del cliente y la almacena en el diccionario llamado: sesion_cliente. A su vez, valida que los datos ingresados "
    sean correctos y no estén vacíos. """

    ID_cliente = input("Ingrese el ID del cliente: ")
    if not ID_cliente or ID_cliente.strip() == "":
        print("El ID del cliente no puede estar vacío. Por favor, ingrese un valor válido.")
        return
    duracion = int(input("Ingrese la duración de la sesión (en segundos): "))
    if duracion <= 0:
        print("La duración no puede ser negativa o 0. Por favor, ingrese un valor válido.")
        return
    numero_clics = int(input("Ingrese el número de clics realizados: "))
    if numero_clics < 0:
        print("El número de clics no puede ser negativo. Por favor, ingrese un valor válido.")
        return
    sesion_cliente["ID Cliente"].append(ID_cliente)
    sesion_cliente["Duración"].append(duracion)
    sesion_cliente["Número de clics"].append(numero_clics)


def clasificacion_compromiso(sesion_cliente):
    """ Clasifica el compromiso del cliente según la duración de la sesión y el número de clics realizados."""
    for duracion, numero_clics in zip(sesion_cliente["Duración"], sesion_cliente["Número de clics"]):
        if duracion > 180  and numero_clics > 8:
            sesion_cliente["Compromiso"].append("Alto")
        elif duracion < 160 and numero_clics < 3:
            sesion_cliente["Compromiso"].append("Bajo")
        else:
            sesion_cliente["Compromiso"].append("Medio")


def main():
    while True:
        try:
            opcion = int(input("Ingrese 1 para recolectar datos o 2 para salir: "))
            if opcion == 1:
                recolectar_datos()
            elif opcion == 2:
                for valor in sesion_cliente.values():
                    if not valor:
                        print("No se han recolectado datos. Por favor, ingrese datos antes de salir.")
                        break
                    else:
                        clasificacion_compromiso(sesion_cliente)
                        for i in range(len(sesion_cliente["ID Cliente"])):
                            print(f"Cliente ID: {sesion_cliente['ID Cliente'][i]}, Compromiso: {sesion_cliente['Compromiso'][i]}")
                        break
                break
            else:
                print("Opción inválida. Por favor, ingrese 1 o 2.")
            
        except ValueError:
            print("Por favor, ingrese un número válido.")


        

main()
