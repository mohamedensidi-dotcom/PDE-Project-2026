from connect_db import ConnectDB


class MoneyDB(ConnectDB):
    def create(self):
        self.cur.execute("""CREATE TABLE IF NOT EXISTS money
                            (
                        id INTEGER PRIMARY KEY,
                        tripid INTEGER,
                        name TEXT,
                        amount REAL
                            )""")
        self.conn.commit()

    def add(self, t, n, a):
        self.cur.execute("INSERT INTO money(tripid,name,amount) VALUES(?,?,?)", (t, n, a))
        self.conn.commit()