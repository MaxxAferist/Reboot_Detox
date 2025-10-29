from psycopg2.pool import ThreadedConnectionPool


class PostgresManager:
    def __init__(self, db_host, db_port, db_name, db_user, db_password):
        self.db_host = db_host
        self.db_port = db_port
        self.db_name = db_name
        self.db_user = db_user
        self.db_password = db_password
        self.connectToDatabase()

    def connectToDatabase(self):
        try:
            self.connection_pool = ThreadedConnectionPool(
                minconn=1,
                maxconn=10,
                host=self.db_host,
                port=self.db_port,
                database=self.db_name,
                user=self.db_user,
                password=self.db_password
            )
            print("[INFO] Database connected")
        except Exception as e:
            print(f"[INFO] Database is not connected: {e}")

    def createTables(self):
        conn = self.connection_pool.getconn()
        try:
            with conn.cursor() as cursor:
                cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id SERIAL PRIMARY KEY,
                    user_tg_id TEXT NOT NULL,
                    username TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );""")
            conn.commit()
        except Exception as e:
            print(f"Database manager error: {e}")
        finally:
            self.connection_pool.putconn(conn)

    def __exit__(self):
        self.connection_pool.closeall()
