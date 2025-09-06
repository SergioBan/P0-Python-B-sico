class Fruteria:
    def __init__(self):
        # Diccionario con ID : (Fruta, Precio)
        self.catalogo = {
            1: ("Manzana", 35),
            2: ("Platano", 20),
            3: ("Papaya", 45),
            4: ("Pera", 45),
            5: ("Sandia", 60)
        }

    def imprimir_catalogo(self):
        print("\n--- Catálogo de frutas ---")
        for id_fruta, (fruta, precio) in self.catalogo.items():
            print(f"{id_fruta}) {fruta}: ${precio} por kg")
        print("--------------------------\n")

    def calcular_total(self, lista_frutas):
        total = 0
        for id_fruta, cantidad in lista_frutas:
            if id_fruta in self.catalogo:
                fruta, precio = self.catalogo[id_fruta]
                total += precio * cantidad
            else:
                print(f"No existe fruta con ID {id_fruta}")
        return total

    def menu(self):
        while True:
            opcion = input("Tienda Bañuelos\nBienvenido elija una opcion:\n1) Ver catalogo de frutas\n2) Comprar frutas\n3) Salir\n> ")

            if opcion == "1":
                self.imprimir_catalogo()

            elif opcion == "2":
                compras = []
                self.imprimir_catalogo()
                while True:
                    try:
                        id_fruta = int(input("Ingrese el ID de la fruta (0 para terminar): "))
                        if id_fruta == 0:
                            break
                        cantidad = int(input("Ingrese la cantidad (en kg): "))
                        compras.append((id_fruta, cantidad))
                    except ValueError:
                        print("Entrada inválida, intente de nuevo.")

                total = self.calcular_total(compras)
                print(f"\nTotal a pagar: ${total}\n")

            elif opcion == "3":
                print("Gracias por visitar la Tienda Bañuelos 🍎🍌🍉")
                break

            else:
                print("Opción no válida. Intente de nuevo.\n")


# Ejecutar el programa
tienda = Fruteria()
tienda.menu()

