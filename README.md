# Taller de Servidores - Entrega Final

Este repositorio contiene una solucion completa del taller.

## 1) API con base de datos y validaciones

Se implemento una API REST con FastAPI y SQLite.

- Tabla unica: items.
- Columnas: id, name, price, created_at.
- Endpoint POST /items para insertar una o varias filas.
- Endpoint GET /items para listar filas con paginacion.
- Clases separadas (BaseModel) para request y response de cada endpoint.

Archivos clave:

- app/database.py
- app/main.py
- app/models.py
- app/schemas.py

## 2) Servicio .service para iniciar la API con el sistema

Archivo:

- services/items-api.service

Instalacion:

```bash
cd /home/$USER/servidores
sudo cp services/items-api.service /etc/systemd/system/items-api.service
sudo systemctl daemon-reload
sudo systemctl enable items-api.service
sudo systemctl start items-api.service
sudo systemctl status items-api.service --no-pager
```

## 3) NGROK para publicar la API

Que es ngrok:

- Es un tunel seguro que expone un servicio local a internet mediante URL publica HTTPS.

Archivo de referencia:

- services/ngrok.example.yml

Importante:

- No subir tokens reales a GitHub.
- En este repo, el token esta en modo placeholder.

Instalacion basica en Linux:

```bash
curl -sSL https://ngrok-agent.s3.amazonaws.com/ngrok.asc \
  | sudo tee /etc/apt/trusted.gpg.d/ngrok.asc >/dev/null

echo "deb https://ngrok-agent.s3.amazonaws.com buster main" \
  | sudo tee /etc/apt/sources.list.d/ngrok.list

sudo apt update
sudo apt install ngrok
```

Configurar token local (solo en tu maquina):

```bash
ngrok config add-authtoken TU_TOKEN_AQUI
```

Servicio systemd para ngrok de la API:

- services/ngrok-items-api.service

```bash
sudo cp services/ngrok-items-api.service /etc/systemd/system/ngrok-items-api.service
sudo systemctl daemon-reload
sudo systemctl enable ngrok-items-api.service
sudo systemctl start ngrok-items-api.service
sudo systemctl status ngrok-items-api.service --no-pager
```

## 4) Segundo servicio + .service + NGROK

Servicio elegido: n8n (con Docker Compose).

Archivos:

- n8n/docker-compose.yml
- services/n8n.service
- services/ngrok-n8n.service

Levantar n8n local:

```bash
cd /home/$USER/servidores/n8n
docker compose up -d || docker-compose up -d
```

Instalar servicio systemd de n8n:

```bash
cd /home/$USER/servidores
sudo cp services/n8n.service /etc/systemd/system/n8n.service
sudo systemctl daemon-reload
sudo systemctl enable n8n.service
sudo systemctl start n8n.service
sudo systemctl status n8n.service --no-pager
```

Instalar servicio systemd de ngrok para n8n:

```bash
cd /home/$USER/servidores
sudo cp services/ngrok-n8n.service /etc/systemd/system/ngrok-n8n.service
sudo systemctl daemon-reload
sudo systemctl enable ngrok-n8n.service
sudo systemctl start ngrok-n8n.service
sudo systemctl status ngrok-n8n.service --no-pager
```

Nota:

- En cuenta gratuita de ngrok normalmente se usa un tunel activo a la vez.
- Si necesitas alternar entre API y n8n, detiene uno y activa el otro.
