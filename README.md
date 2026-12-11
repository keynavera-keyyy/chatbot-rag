# Chatbot RAG de cuidado de perros y gatos

Chatbot que responde preguntas sobre el cuidado de perros y gatos usando el diseño RAG. Cuando alguien hace una pregunta, el sistema busca los fragmentos de texto más parecidos en PostgreSQL con pgvector y se los manda a un LLM para que conteste solo con esa información.

Hecho con FastAPI, PostgreSQL + pgvector y OpenRouter (modelo de embeddings `baai/bge-m3` y LLM `mistralai/mistral-small-3.2-24b-instruct`).

## Cómo lo instalé

Lo hice en una **Chromebook**. Como ahí no se puede instalar Docker Desktop, usé el Linux que trae la Chromebook y le instalé Docker. La base de datos corre en Docker (opción A de la guía) y Python corre directo en Linux con un entorno virtual.

## Requisitos

- Linux (en Chromebook: Configuración, buscar "Linux" y activar el entorno de desarrollo).
- Docker con Docker Compose.
- Python 3.12 o más nuevo.
- Una clave de OpenRouter.

Para instalar lo necesario en Linux:

```bash
sudo apt update
curl -fsSL https://get.docker.com | sudo sh
sudo usermod -aG docker $USER
sudo apt install -y python3-venv python3-pip git
```

Después de `usermod` hay que reiniciar Linux (clic derecho en Terminal y "Apagar Linux") para poder usar `docker` sin `sudo`.

## Pasos para levantar el proyecto

**1. Clonar el repositorio**

```bash
git clone <url-del-repositorio>
cd chatbot-rag
```

**2. Encender la base de datos**

```bash
docker compose up -d
docker compose logs db
```

La primera vez Postgres ejecuta `sql/01-esquema.sql` y crea la extensión `vector`, las tablas `fragmentos` y `usuarios` y el índice HNSW. El log debe terminar con `database system is ready to accept connections`.

**3. Crear el entorno de Python**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**4. Crear el archivo `.env`**

```bash
cp .env.example .env
```

Abrir `.env` y llenar:

- `DATABASE_URL`: ya viene lista para Docker.
- `OPENROUTER_API_KEY`: la clave de OpenRouter.
- `JWT_SECRET`: una cadena al azar. Se puede sacar con `python3 -c "import secrets; print(secrets.token_hex(32))"`.

El `.env` no se sube a Git (está en `.gitignore`).

**5. Crear los usuarios**

```bash
python -m app.crear_usuario admin@ejemplo.com admin
python -m app.crear_usuario usuario@ejemplo.com usuario
```

Cada comando pide una contraseña de 8 a 64 caracteres.

**6. Encender la API**

```bash
uvicorn app.main:app --reload
```

**7. Cargar los fragmentos**

Abrir http://localhost:8000, entrar como admin y dar clic en **Cargar ejemplo.json**. Se cargan los 24 fragmentos con su vector. Solo hay que hacerlo una vez, si no se duplican.

Listo, ya se puede usar el chat.

## Cómo encenderlo otro día

```bash
cd ~/chatbot-rag
source .venv/bin/activate
docker compose up -d
uvicorn app.main:app --reload
```

Para apagar: `Ctrl + C` en la terminal de uvicorn y `docker compose stop`. Los datos se quedan guardados.

## Páginas

- `login.html`: inicio de sesión. El admin entra a `admin.html` y el usuario a `chat.html`.
- `chat.html`: hacer preguntas. Muestra la respuesta y las fuentes.
- `admin.html`: ver, agregar y borrar fragmentos.

La documentación de la API está en http://localhost:8000/docs.

## Endpoints

| Método y ruta | Rol | Qué hace |
|---|---|---|
| `POST /auth/login` | Público | Devuelve el token y el rol |
| `POST /admin/fragmentos` | admin | Agrega y vectoriza un fragmento |
| `POST /admin/fragmentos/lote` | admin | Carga de 1 a 100 fragmentos |
| `GET /admin/fragmentos` | admin | Lista los fragmentos |
| `DELETE /admin/fragmentos/{id}` | admin | Borra un fragmento |
| `POST /consulta` | usuario o admin | Devuelve los 5 fragmentos más parecidos con su similitud |
| `POST /chat` | usuario o admin | Responde la pregunta con el LLM |

## Estructura

```
chatbot-rag/
├── .env.example
├── .gitignore
├── docker-compose.yml
├── requirements.txt
├── evaluacion.md
├── sql/01-esquema.sql
├── app/
│   ├── config.py
│   ├── db.py
│   ├── openrouter.py
│   ├── auth.py
│   ├── crear_usuario.py
│   └── main.py
└── static/
    ├── index.html, login.html, chat.html, admin.html
    ├── app.js
    ├── estilos.css
    └── ejemplo.json
```

## Notas

- `SIMILITUD_MIN` quedó en 0.55. En `evaluacion.md` explico por qué.
- Los textos de `ejemplo.json` son de práctica y no están revisados por un veterinario.
- Las contraseñas se guardan con bcrypt y el token vence en 8 horas.
- Postgres y la API solo responden en la computadora (127.0.0.1).
