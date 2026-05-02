import sqlite3


class ConnectDB:
    shared_conn = None

    def __init__(self):

        if ConnectDB.shared_conn is None:
            ConnectDB.shared_conn = sqlite3.connect("travel.db", timeout=20, check_same_thread=False)

        self.conn = ConnectDB.shared_conn
        self.cur = self.conn.cursor()