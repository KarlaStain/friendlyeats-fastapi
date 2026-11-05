# FriendlyEats FastAPI — Sprint 1

App para promocionar restaurantes populares de la zona. Sprint 1: CRUD completo de restaurantes en **Firestore (emulador local)** con FastAPI + vistas HTML (Jinja2). Sin autenticación, reseñas, imágenes propias ni despliegue (sprints posteriores).

## Requisitos

Python 3.10+, Node.js, Java (lo exige el emulador de Firestore) y Firebase CLI (`npm install -g firebase-tools`).

## Puesta en marcha

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
cp .env.example .env               # ya viene uno listo para el emulador

# Terminal 1: emulador (UI en http://localhost:4000)
firebase emulators:start --only firestore

# Terminal 2: app (http://localhost:8000)
uvicorn app.main:app --reload

# Datos semilla (10 restaurantes) y pruebas
python -m scripts.seed
pytest -v
```

Para vincular un proyecto real: `firebase login`, `firebase use --add` (o edita `.firebaserc`) y pon tu ID en `FIREBASE\_PROJECT\_ID`. El prefijo `demo-` permite usar solo el emulador sin proyecto real.

## Rutas

|Vista HTML|Descripción|
|-|-|
|`GET /`|Listado con filtros (ciudad, categoría, precio) y orden|
|`GET /restaurants/new`|Formulario de alta|
|`GET /restaurants/{id}`|Detalle, botones Editar / Eliminar|
|`GET /restaurants/{id}/edit`|Formulario de edición|

|API|Descripción|
|-|-|
|`GET /health`|`{"status": "ok"}`|
|`POST /api/v1/restaurants`|Crea (201, devuelve ID; avgRating=0, numRatings=0)|
|`GET /api/v1/restaurants`|Lista (límite 20, `order\_by=name\|avgRating`, `limit`, `start\_after`, filtros)|
|`GET /api/v1/restaurants/{id}`|Detalle (404 si no existe)|
|`PATCH /api/v1/restaurants/{id}`|Actualiza solo `name, category, city, price, photoUrl`|
|`DELETE /api/v1/restaurants/{id}`|204 o 404|

Documentación interactiva: http://localhost:8000/docs

## Arquitectura (por capas)

`api/` (rutas) → `services/` (reglas y errores HTTP) → `repositories/` (único acceso a Firestore) → `core/firebase.py` (cliente). `domain/schemas.py` valida con Pydantic. Plantillas en `app/templates`, estáticos en `static/`.

## Decisiones

* El cliente de Firestore se crea de forma perezosa (`get\_db`), así importar la app no requiere emulador.
* Las pruebas inyectan un repositorio en memoria (`tests/conftest.py`) con `dependency\_overrides`; no necesitan emulador.
* `photoUrl` es opcional y debe ser http(s); en la UI hay imagen de respaldo si no carga.
* `.gitignore` excluye `.env` y `secrets/` (cuenta de servicio) pero **no** `firebase.json`.
* Filtros + orden en Firestore real pueden pedir índices compuestos (el emulador no); el enlace para crearlos aparece en el error.
* Roles: visitante (listar/ver), administrador (crear/editar/eliminar) y el equipo de desarrollo. Sin login en este sprint, cualquiera puede administrar; Auth y reglas llegan en el Sprint 2.
* El formulario permite capturar calificación y reseñas solo para cargar datos de prueba. Por defecto valen 0; las reseñas reales se implementarán en un sprint posterior.

