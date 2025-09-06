# Archivo: Fruteria.py

class Fruteria:
    def __init__(self, nombre, frutas):
        """
        Constructor de la frutería.
        :param nombre: Nombre de la tienda (ej. "Tienda Bañuelos")
        :param frutas: Diccionario con frutas y sus precios. Ej: {"Manzana": 35, "Platano": 20}
        """
        self.nombre = nombre
        self.catalogo = frutas

    def calcular_total(self, lista_compras):
        """
        Calcula el costo total de una lista de compras.
        """
        total = 0
        for fruta, cantidad in lista_compras:
            if fruta in self.catalogo:
                total += self.catalogo[fruta] * cantidad
            else:
                print(f"No existe la fruta: {fruta}")
        return total

    def get_nombre(self):
        """Recupera el nombre de la frutería."""
        return self.nombre

    def get_precio(self, fruta):
        """Recupera el precio de una fruta específica."""
        return self.catalogo.get(fruta, None)

    def get_lista_frutas(self):
        """Recupera la lista completa de frutas y precios disponibles."""
        return self.catalogo

    def imprimir_catalogo(self):
        """Muestra el catálogo de frutas con precios."""
        print(f"\n--- Catálogo de {self.nombre} ---")
        for fruta, precio in self.catalogo.items():
            print(f"{fruta}: ${precio} por kg")
        print("--------------------------\n")


# ========================
# Programa principal con menú de múltiples fruterías
# ========================
if __name__ == "__main__":
    fruterias = []  # Lista de fruterías creadas

    while True:
        opcion_principal = input(
            "\n=== Menú Principal ===\n"
            "1) Crear una nueva frutería\n"
            "2) Ver fruterías creadas\n"
            "3) Elegir una frutería para usar\n"
            "4) Salir\n> "
        )

        if opcion_principal == "1":
            nombre = input("Ingrese el nombre de la nueva frutería: ")
            frutas = {}
            while True:
                fruta = input("Ingrese una fruta (o 'fin' para terminar): ").capitalize()
                if fruta.lower() == "fin":
                    break
                try:
                    precio = int(input(f"Ingrese el precio por kilo de {fruta}: "))
                    frutas[fruta] = precio
                except ValueError:
                    print("Precio inválido. Intente de nuevo.")
            fruterias.append(Fruteria(nombre, frutas))
            print(f"Frutería '{nombre}' creada con éxito.")

        elif opcion_principal == "2":
            if not fruterias:
                print("No hay fruterías creadas todavía.")
            else:
                print("\n--- Fruterías disponibles ---")
                for i, tienda in enumerate(fruterias, start=1):
                    print(f"{i}) {tienda.get_nombre()}")

        elif opcion_principal == "3":
            if not fruterias:
                print("Primero debe crear una frutería.")
                continue

            print("\n--- Seleccione una frutería ---")
            for i, tienda in enumerate(fruterias, start=1):
                print(f"{i}) {tienda.get_nombre()}")
            try:
                seleccion = int(input("Ingrese el número de la frutería: "))
                if 1 <= seleccion <= len(fruterias):
                    tienda = fruterias[seleccion - 1]

                    # Menú interno de la frutería
                    while True:
                        opcion = input(
                            f"\n{tienda.get_nombre()}\n"
                            "Bienvenido, elija una opción:\n"
                            "1) Ver catálogo de frutas\n"
                            "2) Comprar frutas\n"
                            "3) Consultar precio de una fruta\n"
                            "4) Salir al menú principal\n> "
                        )

                        if opcion == "1":
                            tienda.imprimir_catalogo()

                        elif opcion == "2":
                            compras = []
                            tienda.imprimir_catalogo()
                            while True:
                                fruta = input("Ingrese el nombre de la fruta (o 'fin' para terminar): ").capitalize()
                                if fruta.lower() == "fin":
                                    break
                                if fruta not in tienda.get_lista_frutas():
                                    print("Esa fruta no existe en la tienda.")
                                    continue
                                try:
                                    cantidad = int(input(f"Ingrese la cantidad de {fruta} (en kg): "))
                                    compras.append((fruta, cantidad))
                                except ValueError:
                                    print("Por favor, ingrese un número válido.")

                            total = tienda.calcular_total(compras)
                            print(f"\nTotal a pagar: ${total}\n")

                        elif opcion == "3":
                            fruta = input("Ingrese el nombre de la fruta para consultar el precio: ").capitalize()
                            precio = tienda.get_precio(fruta)
                            if precio is not None:
                                print(f"El precio de {fruta} es: ${precio} por kg")
                            else:
                                print("Esa fruta no existe en la tienda.")

                        elif opcion == "4":
                            print(f"Saliendo de {tienda.get_nombre()}...")
                            break
                        else:
                            print("Opción no válida. Intente de nuevo.")

                else:
                    print("Número inválido.")
            except ValueError:
                print("Entrada inválida. Intente de nuevo.")

        elif opcion_principal == "4":
            print("¡Gracias por usar el sistema de fruterías! 🍎🍌🍉")
            break

        else:
            print("Opción no válida. Intente de nuevo.")
