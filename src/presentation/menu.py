from src.domain.destination import Destination


def read_destination():
    name = input('Nombre: ').strip()
    country = input('País: ').strip()
    description = input('Descripción: ').strip()
    cost = int(input('Costo base: '))
    return Destination(name, country, description, cost)


def show_destination(row):
    print(f'ID: {row[0]} | Nombre: {row[1]} | País: {row[2]}')
    print(f'Descripción: {row[3]} | Costo: {row[4]} | Estado: {"Activo" if row[5] else "Inactivo"}')


def menu(service):
    while True:
        print('\n=== GESTIÓN DE DESTINOS ===')
        print('1. Registrar destino\n2. Listar destinos\n3. Buscar destino\n4. Modificar destino\n5. Retirar destino\n0. Salir')
        option = input('Opción: ').strip()
        try:
            if option == '0':
                break
            elif option == '1':
                service.create(read_destination())
                print('Destino registrado correctamente')
            elif option == '2':
                rows = service.list_all()
                if not rows:
                    print('No hay destinos registrados')
                for row in rows:
                    show_destination(row)
            elif option == '3':
                row = service.find_by_id(int(input('ID: ')))
                if row:
                    show_destination(row)
                else:
                    print('Destino no encontrado')
            elif option == '4':
                destination_id = int(input('ID: '))
                row = service.find_by_id(destination_id)
                if not row or not row[-1]:
                    print('Destino no disponible')
                    continue
                show_destination(row)
                result = service.update(destination_id, read_destination())
                print('Destino actualizado' if result else 'Sin cambios')
            elif option == '5':
                destination_id = int(input('ID: '))
                if input('¿Retirar destino? (s/n): ').strip().lower() == 's':
                    result = service.deactivate(destination_id)
                    print('Destino retirado' if result else 'Destino no disponible')
            else:
                print('Opción inválida')
        except ValueError as error:
            print('Datos inválidos:', error)
        except Exception:
            print('No se pudo completar la operación')
