from connect_db import ConnectDB

class TripDB(ConnectDB):
    def create(self):
        self.cur.execute("""CREATE TABLE IF NOT EXISTS trips(
            id INTEGER PRIMARY KEY,
            username TEXT,
            place TEXT,
            country TEXT,
            budget REAL
        )""")
        self.conn.commit()

    def add_trip(self, user, place, country, budget):
        self.cur.execute("INSERT INTO trips(username,place,country,budget) VALUES(?,?,?,?)",
                         (user, place, country, budget))
        self.conn.commit()

    def all_trips(self, user):
        self.cur.execute("SELECT * FROM trips WHERE username=?", (user,))
        return self.cur.fetchall()