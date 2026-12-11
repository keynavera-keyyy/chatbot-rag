import psycopg
from psycopg.rows import dict_row
from .config import DATABASE_URL

def conectar() -> psycopg.Connection:
    """Abre una conexión. Úsala con `with`: al salir hace commit y la cierra."""
    return psycopg.connect(DATABASE_URL, row_factory=dict_row)
