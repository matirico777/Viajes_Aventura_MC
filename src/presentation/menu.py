from src.domain.destination import Destination

def read_destination():
    return Destination(input("Nombre: ").strip(), input("País: ").strip(), input("Descripción: ").strip(), int(input("Costo: ")))

def menu(service):
    while True:
        print("\n1. Registrar destino\n2. Listar destinos\n3. Modificar destino\n4. Retirar destino\n0. Salir")
        option = input("Opción: ")
        try:
            if option == "0":
                break
            if option == "1":
                service.create(read_destination())
                print("Destino registrado")
            elif option == "2":
                for row in service.list_all():
                    print(*row[:-1], "Activo" if row[-1] else "Inactivo", sep=" | ")
            elif option == "3":
                result = service.update(int(input("ID: ")), read_destination())
                print("Destino actualizado" if result else "Sin cambios")
            elif option == "4":
                result = service.deactivate(int(input("ID: ")))
                print("Destino retirado" if result else "Destino no disponible")
            else:
                print("Opción inválida")
        except Exception as error:
            print("Error:", error)
