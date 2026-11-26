class DestinationDAO:
    def __init__(self, connection, engine):
        self.connection = connection
        self.marker = '%s' if engine == 'mysql' else '?'

    def execute(self, sql, values=(), read=False):
        cursor = self.connection.cursor()
        try:
            cursor.execute(sql.replace('?', self.marker), values)
            result = cursor.fetchall() if read else cursor.rowcount
            self.connection.commit()
            return result
        except Exception:
            self.connection.rollback()
            raise
        finally:
            cursor.close()

    def create(self, destination):
        return self.execute('INSERT INTO destinations (name, country, description, base_cost) VALUES (?, ?, ?, ?)', (destination.name, destination.country, destination.description, destination.base_cost))

    def list_all(self):
        return self.execute('SELECT destination_id, name, country, description, base_cost, active FROM destinations ORDER BY destination_id', read=True)

    def find_by_id(self, destination_id):
        rows = self.execute('SELECT destination_id, name, country, description, base_cost, active FROM destinations WHERE destination_id=?', (destination_id,), read=True)
        return rows[0] if rows else None

    def update(self, destination_id, destination):
        return self.execute('UPDATE destinations SET name=?, country=?, description=?, base_cost=? WHERE destination_id=? AND active=1', (destination.name, destination.country, destination.description, destination.base_cost, destination_id))

    def deactivate(self, destination_id):
        return self.execute('UPDATE destinations SET active=0 WHERE destination_id=? AND active=1', (destination_id,))
