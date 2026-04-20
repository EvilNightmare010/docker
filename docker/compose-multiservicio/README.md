# Docker Compose (multiservicio)

Esta carpeta contiene la parte del taller donde se investiga Docker Compose y se hace una implementación práctica.

## Qué es Docker Compose

Docker Compose es una herramienta para levantar aplicaciones de varios contenedores usando un archivo declarativo llamado docker-compose.yml.

## Cuándo se usa

Se usa cuando una solución tiene varios servicios que deben iniciar juntos y comunicarse entre sí.

Ejemplos comunes:

- API + base de datos.
- Frontend + backend + cache.
- Ambientes de desarrollo locales para equipos.

## Cómo se arranca y cómo se detiene

```bash
cd /home/$USER/servidores/docker/compose-multiservicio

# Arranca contenedores en segundo plano
docker compose up -d || docker-compose up -d

# Muestra estado de servicios
docker compose ps || docker-compose ps

# Muestra logs del stack
docker compose logs -f || docker-compose logs -f

# Detiene servicios sin borrarlos
docker compose stop || docker-compose stop

# Detiene y elimina contenedores/redes
docker compose down || docker-compose down

# Detiene y elimina tambien volumenes
docker compose down -v || docker-compose down -v
```

## Servicios implementados en esta práctica

- whoami: servicio HTTP simple para validar tráfico web en localhost:8088.
- redis: cache en memoria con persistencia activada.
- web_demo (nginx): segundo servicio web para validación visual en localhost:8089.

## Validaciones sugeridas

```bash
curl -s http://localhost:8088

docker compose ps || docker-compose ps

docker compose logs --tail 50 || docker-compose logs --tail 50
```
