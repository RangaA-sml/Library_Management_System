from contextlib import contextmanager
import psycopg
from psycopg.rows import dict_row
from app.config import config
class Database:
    @contextmanager
    def get_cursor(self):
        with psycopg.connect(**config.get_db_config(), row_factory=dict_row, connect_timeout=5) as conn:
            with conn.cursor() as cursor:
                yield cursor
db=Database()
