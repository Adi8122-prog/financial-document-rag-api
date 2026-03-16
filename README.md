# FinDocs — Financial Document Management API

A FastAPI application for storing, managing, and semantically analyzing financial documents using RAG (Retrieval-Augmented Generation).

## Tech Stack

- **FastAPI** — REST API framework
- **PostgreSQL** — relational database (via SQLAlchemy + Alembic)
- **Qdrant** — vector database for document embeddings
- **LangChain** — document processing and chunking
- **sentence-transformers** — embedding model (`all-MiniLM-L6-v2`)
- **JWT** — authentication tokens
- **Docker Compose** — local orchestration

---

## Project Structure

```
findocs/
├── app/
│   ├── api/
│   │   └── routes/
│   │       ├── auth.py          # /auth/register, /auth/login
│   │       ├── documents.py     # /documents CRUD
│   │       ├── roles.py         # /roles and /users role management
│   │       └── rag.py           # /rag semantic search & indexing
│   ├── core/
│   │   ├── config.py            # settings loaded from .env
│   │   └── security.py          # JWT helpers, password hashing
│   ├── db/
│   │   ├── session.py           # SQLAlchemy engine + session
│   │   └── base.py              # metadata import collector
│   ├── models/                  # ORM models
│   ├── schemas/                 # Pydantic request/response schemas
│   ├── services/                # business logic layer
│   └── utils/
│       └── pdf_extractor.py     # text extraction helpers
├── alembic/                     # DB migrations
├── tests/
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── .env.example
```

---

## Quick Start

### 1. Clone and configure

```bash
git clone <your-repo-url>
cd findocs
cp .env.example .env
# Edit .env with your secrets
```

### 2. Run with Docker Compose

```bash
docker-compose up --build
```

This starts:
- PostgreSQL on port `5432`
- Qdrant on port `6333`
- FastAPI app on port `8000`

### 3. Run migrations

```bash
docker-compose exec app alembic upgrade head
```

### 4. Access the API docs

Open [http://localhost:8000/docs](http://localhost:8000/docs)

---

## Running Locally (without Docker)

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Make sure PostgreSQL and Qdrant are running locally
alembic upgrade head
uvicorn app.main:app --reload
```

---

## API Overview

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Login and receive JWT token |

### Documents
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/documents/upload` | Upload a financial document (PDF) |
| GET | `/documents` | List all accessible documents |
| GET | `/documents/{id}` | Get document metadata |
| DELETE | `/documents/{id}` | Delete a document |
| GET | `/documents/search` | Search by metadata fields |

### Roles & Permissions
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/roles/create` | Create a new role (Admin only) |
| POST | `/users/assign-role` | Assign role to a user |
| GET | `/users/{id}/roles` | View roles for a user |
| GET | `/users/{id}/permissions` | View permissions for a user |

### RAG (Semantic Search)
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/rag/index-document` | Chunk + embed + store in Qdrant |
| DELETE | `/rag/remove-document/{id}` | Remove embeddings from Qdrant |
| POST | `/rag/search` | Semantic search over documents |
| GET | `/rag/context/{document_id}` | Get all chunks for a document |

---

## Role Permissions

| Role | Permissions |
|------|-------------|
| Admin | Full access |
| Analyst | Upload, edit documents |
| Auditor | Review/read documents |
| Client | View own company's documents |

---

## Example: Semantic Search

```bash
curl -X POST http://localhost:8000/rag/search \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"query": "financial risk related to high debt ratio", "top_k": 5}'
```

---

## Running Tests

```bash
pytest tests/ -v
```

---

## Environment Variables

See `.env.example` for all required variables.
