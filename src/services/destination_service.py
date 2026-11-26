class DestinationService:
    def __init__(self, dao):
        self.dao = dao

    def validate(self, destination):
        if not destination.name.strip() or not destination.country.strip():
            raise ValueError("El nombre y el país son obligatorios")
        if len(destination.name) > 120 or len(destination.country) > 80 or len(destination.description) > 1000:
            raise ValueError("Texto demasiado largo")
        if not 0 <= destination.base_cost <= 999999999999:
            raise ValueError("Costo inválido")

    def create(self, destination):
        self.validate(destination)
        return self.dao.create(destination)

    def list_all(self):
        return self.dao.list_all()

    def update(self, destination_id, destination):
        self.validate(destination)
        return self.dao.update(destination_id, destination)

    def deactivate(self, destination_id):
        return self.dao.deactivate(destination_id)
