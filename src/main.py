from src.persistence.connection import connect, initialize
from src.persistence.destination_dao import DestinationDAO
from src.services.destination_service import DestinationService
from src.presentation.menu import menu

def main():
    connection, engine = connect()
    try:
        initialize(connection, engine)
        menu(DestinationService(DestinationDAO(connection, engine)))
    finally:
        connection.close()

if __name__ == "__main__":
    main()
