from connect_db import ConnectDB

class UserDB(ConnectDB):
    def create(self):
        self.cur.execute("""CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY,
            username TEXT,
            password TEXT
        )""")
        self.conn.commit()

    def add(self, u, p):
        self.cur.execute("INSERT INTO users(username,password) VALUES(?,?)", (u, p))
        self.conn.commit()

    def check(self, u, p):
        self.cur.execute("SELECT * FROM users WHERE username=? AND password=?", (u, p))
        return self.cur.fetchone()