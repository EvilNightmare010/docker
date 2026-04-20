FROM python:3.12-alpine3.22

# Mejora salida de logs y evita archivos .pyc innecesarios.
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Actualiza paquetes de Alpine para reducir vulnerabilidades conocidas de la capa base.
RUN apk --no-cache upgrade

# Instala dependencias de Python en la imagen.
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copia la API FastAPI al contenedor.
COPY app ./app

# Directorio persistente para la base SQLite.
RUN mkdir -p /app/data

# Ruta por defecto de SQLite dentro del contenedor.
ENV DATABASE_URL=sqlite:////app/data/items.db

EXPOSE 8010

# Uvicorn expone la API para pruebas locales y systemd.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8010"]