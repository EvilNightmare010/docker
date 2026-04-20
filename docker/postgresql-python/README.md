# PostgreSQL en Docker + Python

Esta carpeta cumple el requerimiento del taller de usar la imagen oficial de PostgreSQL desde Docker Hub y conectarse desde Python para crear tabla, insertar y consultar datos.

## Archivos

- `docker-compose.yml`: levanta PostgreSQL en el puerto local `5433`.
- `requirements.txt`: dependencias Python (`psycopg2-binary` y `python-dotenv`).
- `.env.example`: variables de conexion reutilizables.
- `postgres_demo.py`: script que crea tabla, inserta una fila y ejecuta `SELECT`.

## Pasos de ejecución

```bash
cd /home/$USER/servidores/docker/postgresql-python

# 1) Levantar PostgreSQL
docker compose up -d || docker-compose up -d

# 2) Verificar estado del contenedor
docker compose ps || docker-compose ps

# 3) Preparar entorno Python
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env

# 4) Ejecutar prueba completa
python3 postgres_demo.py
```

Nota:

- El script carga automaticamente las variables del archivo `.env`.

## Salida esperada

- Mensaje de conexion exitosa.
- Confirmacion de tabla creada/verificada.
- Fila insertada con `id` y `creado_en`.
- Listado de filas devuelto por `SELECT`.

## Apagado del entorno

```bash
docker compose down
docker-compose down
```
