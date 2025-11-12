# Strawberry Continents API

![Python](https://img.shields.io/badge/python-3.12.7-blue)
![Strawberry](https://img.shields.io/badge/strawberry-0.250.0-purple)
![FastAPI](https://img.shields.io/badge/fastapi-0.115.0-brightgreen)
![Render](https://img.shields.io/badge/render-deployed-blue)

**Minimal GraphQL API with Strawberry + FastAPI**

> Returns 7 continents via `POST /graphql`

---

## Query Example

```graphql
{
  continents {
    code
    name
  }
}
```

---

## Endpoints

| Path      | Method | Description                     |
|-----------|--------|---------------------------------|
| `/`       | `GET`  | Health check + usage info       |
| `/graphql`| `POST` | GraphQL endpoint                |
| `/graphql`| `GET`  | **GraphiQL UI** (interactive)   |
| `/docs`   | —      | **Disabled** (`include_in_schema=False`) |
---

## Technology Stack

- **Strawberry GraphQL** – type-safe GraphQL server
- **FastAPI** – high-performance web framework
- **httpx** – async HTTP client
- **Render.com** – zero-config deployment
- **Python 3.12.7**
