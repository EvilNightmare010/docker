# Taller de Sistemas Operativos - Entrega completa (Docker)

Este repositorio contiene la solución completa del taller.

Orden propuesto para cumplir el taller:

- El punto 1 se resuelve en la carpeta principal del proyecto (servidores).
- El punto 2 y el punto 3 se resuelven dentro de la carpeta docker.

## Estructura final de entrega

```text
servidores/
|- app/
|- services/
|- docker/
|  |- README.md
|  |- compose-multiservicio/
|  |  |- README.md
|  |  |- docker-compose.yml
|  |- postgresql-python/
|     |- README.md
|     |- docker-compose.yml
|     |- requirements.txt
|     |- .env.example
|     |- postgres_demo.py
|- Dockerfile
|- README.md
```

## Punto 1 - API del taller Actividad Servidores

### 1.a Dockerfile de la imagen

Se creo un Dockerfile en la raíz del proyecto para empaquetar la API FastAPI.

Archivo:

- Dockerfile

Resumen del Dockerfile:

- Usa python:3.12-slim como imagen base.
- Define variables de entorno para logs claros y sin archivos pyc.
- Copia requirements.txt e instala dependencias.
- Copia la carpeta app con el codigo de la API.
- Crea /app/data para guardar SQLite de forma persistente.
- Expone el puerto 8010.
- Inicia uvicorn con app.main:app.

### 1.b Construir el contenedor y validar /docs

Comandos para construir y ejecutar:

```bash
cd /home/$USER/servidores
docker build -t items-api:latest .
docker run --name items-api --rm -p 8010:8010 \
  -e DATABASE_URL=sqlite:////app/data/items.db \
  -v /home/$USER/servidores/items_data:/app/data \
  items-api:latest
```

Validaciones pedidas:

- Abrir en navegador: <http://localhost:8010/docs>
- Probar desde terminal con CURL:

```bash
curl -s http://localhost:8010/

curl -s -X POST http://localhost:8010/items \
  -H "Content-Type: application/json" \
  -d '{"items":[{"name":"Cuaderno","price":12500.50}]}'

curl -s "http://localhost:8010/items?limit=10&offset=0"
```

### 1.c Servicio systemd levantando el contenedor

Se actualizó el servicio para que ejecute Docker en vez de uvicorn directo.

Archivo:

- services/items-api.service

Qué hace este service:

- Verifica que Docker este disponible.
- Crea la carpeta items_data para persistencia local.
- Elimina contenedor viejo si existe.
- Construye imagen antes de iniciar.
- Ejecuta el contenedor en el puerto 8010.
- Reinicia automaticamente en caso de fallo.

Instalación y prueba del daemon:

```bash
cd /home/$USER/servidores
sudo cp services/items-api.service /etc/systemd/system/items-api.service
sudo systemctl daemon-reload
sudo systemctl enable items-api.service
sudo systemctl start items-api.service
sudo systemctl status items-api.service --no-pager
```

## Punto 2 - Investigación e implementación con Docker Compose

Carpeta usada:

- docker/compose-multiservicio

### Qué es Docker Compose

Docker Compose es una herramienta para definir y ejecutar aplicaciones de varios contenedores con un solo archivo YAML.

En vez de lanzar muchos comandos docker run, Compose permite declarar servicios, puertos, redes, volumenes y variables en docker-compose.yml.

### Cuándo se usa

Se usa cuando una aplicación no depende de un solo contenedor, por ejemplo:

- API + base de datos.
- Frontend + backend + cache.
- Servicios de desarrollo local que deben arrancar juntos.

### Cómo se arranca y se detiene

Arranque:

```bash
cd /home/$USER/servidores/docker/compose-multiservicio
docker compose up -d || docker-compose up -d
```

Ver estado:

```bash
docker compose ps || docker-compose ps
```

Detener sin borrar:

```bash
docker compose stop || docker-compose stop
```

Detener y borrar contenedores/redes:

```bash
docker compose down || docker-compose down
```

Detener y borrar tambien volumenes:

```bash
docker compose down -v || docker-compose down -v
```

### Implementación usada para demostrar Compose

Servicios levantados en docker-compose.yml:

- whoami (HTTP simple para validar respuesta web en localhost:8088).
- redis (cache con persistencia).
- web_demo con nginx (segunda respuesta web para validar localhost:8089).

## Punto 3 - PostgreSQL con imagen oficial y script Python

Carpeta usada:

- docker/postgresql-python

Objetivo:

1. Levantar PostgreSQL oficial desde Docker Hub.
2. Conectar desde Python.
3. Crear tabla.
4. Insertar una fila.
5. Hacer SELECT para comprobar guardado.

Archivos clave:

- docker/postgresql-python/docker-compose.yml
- docker/postgresql-python/postgres_demo.py
- docker/postgresql-python/requirements.txt
- docker/postgresql-python/.env.example

Comandos:

```bash
cd /home/$USER/servidores/docker/postgresql-python

docker compose up -d || docker-compose up -d
docker compose ps || docker-compose ps

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env

python3 postgres_demo.py
```

El script muestra en consola:

- Conexion exitosa.
- Tabla creada/verificada.
- Fila insertada.
- Resultado de SELECT con la fila guardada.
