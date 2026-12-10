# Shiai Time API

API backend de Shiai Time, una plataforma (tipo Red Social) para la gestión y reserva de clases de
artes marciales.

## Índice

- [Acerca del Proyecto](#acerca-del-proyecto)
- [Características Clave](#características-clave)
- [Arquitectura y Stack Tecnológico](#arquitectura-y-stack-tecnológico)
- [Estructura de la Aplicación](#estructura-de-la-aplicación)
- [Instalación y Ejecución Local](#instalación-y-ejecución-local)
- [Contribución](#contribución)

## Acerca del Proyecto 💡

**Shiai Time API** es el backend de Shiai Time, una aplicación para conectar a
practicantes de artes marciales con dojos e instructores. Expone una API REST para
la reserva de clases, el seguimiento de asistencia y un sistema de clasificación
regional.

> Este repositorio contiene solo el backend (FastAPI). El frontend (Flutter) está
> en: [shiai_time_frontend](https://github.com/Pirrin22/shiai_time_frontend)

## Características Clave 🚀

### ✅ Implementado

- **Autenticación JWT** — registro de usuarios y login con token.
- **CRUD de usuarios** — crear, leer, actualizar y eliminar perfiles.
- **Perfil autenticado** — endpoint `/me` que devuelve el usuario actual.
- **Clasificación** — endpoint de ranking ordenado por puntos.
- **Modelo de datos base** — usuarios, dojos, artes marciales, ubicaciones y seguidores.

### 🚧 En desarrollo

- **API de búsqueda** — filtros por arte marcial, nivel y ubicación.
- **API de reservas** — reserva de clases con estados (e integración de pago).
- **Reseñas** — valoración de dojos y clases.
- **Clasificación regional avanzada** — filtro social ("mis amigos") y posición propia resaltada.

## Arquitectura y Stack Tecnológico 🛠️

| Componente | Tecnología | Propósito |
|---|---|---|
| Framework web | FastAPI | API REST y lógica de negocio |
| ORM | SQLAlchemy | Acceso y mapeo de la base de datos |
| Base de datos | PostgreSQL | Almacenamiento de datos |
| Autenticación | PyJWT + passlib (bcrypt) | Tokens JWT y hash de contraseñas |
| Validación | Pydantic + phonenumbers | Validación de datos y de teléfonos |
| Entorno | python-dotenv | Variables de entorno (`.env`) |
| Servidor | Uvicorn | Servidor ASGI |

La API sigue una estructura modular: cada dominio (usuarios, autenticación,
clasificación) vive en su propio router.

## Estructura de la Aplicación 📂

```
ShiaiTime_backend/
├── main.py          # Punto de entrada de la app FastAPI
├── database.py      # Conexión a la BD (engine y sesión)
├── models.py        # Modelos SQLAlchemy (tablas)
├── schemas.py       # Esquemas Pydantic (validación)
├── security.py      # Autenticación JWT y hash de contraseñas
├── routers/
│   ├── __init__.py
│   ├── auth.py      # Login (genera el token JWT)
│   ├── usuarios.py  # CRUD de usuarios y endpoint /me
│   └── ranking.py   # Endpoint de clasificación
├── .env             # Variables de entorno (no se versiona)
└── README.md
```

## Instalación y Ejecución Local ⚙️

### Requisitos previos

- **Python 3.10+** (el proyecto usa sintaxis moderna)
- **PostgreSQL** en ejecución (por ejemplo, [Postgres.app](https://postgresapp.com/))

### 1. Clonar el repositorio

```bash
git clone https://github.com/Pirrin22/shiai_time_backend.git
cd shiai_time_backend
```

### 2. Crear y activar el entorno virtual

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar las variables de entorno

Crea un archivo `.env` en la raíz del proyecto:

```env
SECRET_KEY=tu_clave_secreta
DATABASE_URL=postgresql+psycopg2://usuario:contraseña@localhost:5432/nombre_db
```

Puedes generar una clave segura con:

```bash
openssl rand -hex 32
```

### 5. Ejecutar el servidor

```bash
uvicorn main:app --reload
```

La API estará disponible en `http://localhost:8000`.

## Contribución 🤝

El proyecto sigue un flujo de trabajo basado en ramas y Pull Requests.

1. **Crea una rama** desde `main` con un nombre descriptivo:
   - `feat/` → nueva funcionalidad
   - `fix/` → corrección de un error
   - `refactor/` → mejora interna sin cambiar comportamiento
   - `chore/` → tareas de mantenimiento
   - `docs/` → documentación

2. **Haz commits enfocados**, uno por cambio lógico, siguiendo Conventional Commits:
   ```
   feat: añadir endpoint de búsqueda
   fix: corregir validación de email
   ```

3. **Abre un Pull Request** hacia `main`, explicando *qué* cambia, *por qué* y *cómo probarlo*.

4. **Revisa y fusiona** el PR, y elimina la rama (local y remota) al terminar.
