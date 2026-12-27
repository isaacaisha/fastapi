# AI Conversations API

Talk with an AI (Claude) through a REST API, keep the conversations and listen to the answers. Built with FastAPI, PostgreSQL, Docker and GitHub Actions.

**Live demo:** [fastapi.siisi.site/docs](https://fastapi.siisi.site/docs)

[![The interactive documentation of the API](static/images/api-docs.jpg)](https://fastapi.siisi.site/docs)

---

## 🚀 Features

- **User Management**: Secure user registration & retrieval with hashed passwords.
- **JWT Authentication**: OAuth2 password flow using `jose`.
- **Conversations & Memories**: CRUD endpoints for asking Claude (Anthropic) and keeping the answers, with daily limits.
- **Voting System**: Upvote/downvote conversations.
- **Dockerized**: Development & production Docker Compose configurations.
- **CI/CD**: Automated tests, Docker image build & push via GitHub Actions.

---

## 📦 Project Structure

```text
/home/siisi-site/fastapi
├── app
│   ├── config.py         # Pydantic settings
│   ├── database.py       # SQLAlchemy engine & session
│   ├── main.py           # FastAPI app creation & startup
│   ├── models.py         # SQLAlchemy ORM models
│   ├── routers
│   │   ├── auth.py
│   │   ├── conversation.py
│   │   ├── user.py       # User endpoints (with unique-email handling)
│   │   └── vote.py
│   ├── schemas.py        # Pydantic request/response models
│   └── utils.py          # Hashing & verification helpers
├── docker-compose-dev.yml # Dev compose (hot-reload, local Postgres)
├── docker-compose-prod.yml# Prod compose (image pull, nginx proxy via systemd)
├── Dockerfile            # Production image definition
├── .env                  # Dev environment variables
├── .env.prod             # Prod environment variables
├── README.md             # ← this file
└── .github/workflows
    └── build_deploy.yml  # CI: test, build, push
```

---

## 🔧 Local Development

1. **Clone**

   ```bash
   git clone https://github.com/isaacaisha/fastapi.git
   cd fastapi
   ```

2. **Dev environment**

   * Copy `.env.example` → `.env` and fill in your credentials.
   * Start services:

     ```bash
     docker compose -f docker-compose-dev.yml up --build
     ```
   * FastAPI available at `http://localhost:8009` (mapped port)
   * Swagger UI: `http://localhost:8009/docs`

3. **Database reset** (dev only):

   ```bash
   docker compose -f docker-compose-dev.yml down -v
   docker compose -f docker-compose-dev.yml up --build
   ```

---

## ⚙️ Production Testing

1. **Prepare `.env.prod`**

   ```bash
   cp .env.prod.example .env.prod
   # Fill in your production values
   ```
2. **Run compose**

   ```bash
   docker compose -f docker-compose-prod.yml up -d --build
   ```
3. **Verify logs**

   ```bash
   docker compose -f docker-compose-prod.yml logs -f
   ```
4. **Access via Nginx**

   * Domain: `https://fastapi.siisi.site`
   * Ensure Nginx proxy targets the container port (e.g. 8001)

---

## 🛠 CI/CD Pipeline

- **On push** or **PR**:

  1. Run `pytest`
  2. Lint & type-check (optional)
  3. Build & push Docker image to Docker Hub

> Secrets needed in GitHub settings: `DOCKER_HUB_USERNAME` and `DOCKER_HUB_TOKEN`. The tests need none.

---

## 📝 API Endpoints

| Method | Path                               | Description                          |
| ------ | ---------------------------------- | ------------------------------------ |
| POST   | `/users/`                          | Create a user (409 if email exists)  |
| GET    | `/users/{id}`                      | Retrieve a user by ID                |
| POST   | `/login`                           | Obtain a JWT token                   |
| POST   | `/conversation/start`              | Ask a question and keep the answer   |
| GET    | `/conversation/private`            | List your own conversations          |
| GET    | `/conversation/summary`            | Summary of the conversation          |
| GET    | `/conversation/audio`              | Listen to the answer                 |
| PUT    | `/conversation/update/{id}`        | Update a conversation                |
| DELETE | `/conversation/delete/{id}`        | Delete a conversation                |
| POST   | `/vote/`                           | Like a conversation                  |

Refer to the **automatic docs** at `/docs` for full schema details.

---

## 📚 Further Improvements

* Add **pagination** to list endpoints.
* Integrate **Redis** for caching heavy queries.
* Secure cookies & CSRF for browser-based clients.
* Add **OpenAPI tags** grouping and descriptions.

---

## 📄 License

MIT © 2025 Siisi
