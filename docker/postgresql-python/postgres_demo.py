import os
import sys
from psycopg2 import connect, sql
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

# Carga variables desde .env cuando el archivo existe en esta carpeta.
load_dotenv()


def get_connection():
    """Crea una conexion usando variables de entorno para facilitar pruebas."""
    return connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5433"),
        dbname=os.getenv("DB_NAME", "taller_db"),
        user=os.getenv("DB_USER", "taller_user"),
        password=os.getenv("DB_PASSWORD", "taller_password"),
        connect_timeout=10,
    )


def main() -> int:
    table_name = os.getenv("DB_TABLE_NAME", "registros_taller")
    insert_name = os.getenv("INSERT_NAME", "Fila creada desde Python")

    try:
        with get_connection() as conn:
            print("Conexion a PostgreSQL establecida correctamente.")

            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                # Crea tabla de ejemplo si no existe.
                create_stmt = sql.SQL(
                    """
                    CREATE TABLE IF NOT EXISTS {} (
                        id SERIAL PRIMARY KEY,
                        nombre VARCHAR(120) NOT NULL,
                        creado_en TIMESTAMPTZ NOT NULL DEFAULT NOW()
                    )
                    """
                ).format(sql.Identifier(table_name))
                cur.execute(create_stmt)
                print(f"Tabla verificada/creada: {table_name}")

                # Inserta una fila y devuelve el registro recien creado.
                insert_stmt = sql.SQL(
                    "INSERT INTO {} (nombre) VALUES (%s) RETURNING id, nombre, creado_en"
                ).format(sql.Identifier(table_name))
                cur.execute(insert_stmt, (insert_name,))
                inserted_row = cur.fetchone()
                print("Fila insertada correctamente:")
                print(inserted_row)

                # Ejecuta SELECT para comprobar persistencia de datos.
                select_stmt = sql.SQL(
                    "SELECT id, nombre, creado_en FROM {} ORDER BY id"
                ).format(sql.Identifier(table_name))
                cur.execute(select_stmt)
                rows = cur.fetchall()

                print("Resultado de SELECT:")
                for row in rows:
                    print(row)

        return 0

    except Exception as exc:
        print("Error durante la prueba PostgreSQL + Python:")
        print(exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())