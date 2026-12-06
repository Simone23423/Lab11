from database.DB_connect import DBConnect
from model.stazione import Stazione
class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_tratte(year):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)

        query = """
            SELECT id, nome, localita,
                   altitudine, binari, attiva
            FROM stazione
        """

        cursor.execute(query)

        id_map = {}

        for row in cursor:
            stazione = Stazione(**row)
            id_map[stazione.id] = stazione

        query = """
            SELECT id_stazione1, id_stazione2
            FROM tratta
            WHERE anno <= %s
        """

        cursor.execute(query, (year,))

        result = []

        for row in cursor:
            stazione1 = id_map[row["id_stazione1"]]
            stazione2 = id_map[row["id_stazione2"]]

            result.append((stazione1, stazione2))

        cursor.close()
        conn.close()

        return result


