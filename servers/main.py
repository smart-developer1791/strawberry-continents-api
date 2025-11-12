"""
Continents GraphQL API
- One endpoint: POST /graphql
- One query: continents { code name }
- External data: https://countries.trevorblades.com/
- No /docs (Swagger) — only GraphiQL
"""

import httpx
import strawberry
from typing import List
from strawberry.fastapi import GraphQLRouter
from fastapi import FastAPI

# =============================================================================
# 1. DATA MODEL: Continent
# =============================================================================
# Represents a continent with ISO code and name
@strawberry.type
class Continent:
    code: str  # ISO 3166-1 alpha-2 code (e.g., "EU")
    name: str  # Full name (e.g., "Europe")


# =============================================================================
# 2. GRAPHQL QUERY RESOLVER
# =============================================================================
@strawberry.type
class Query:
    @strawberry.field
    async def continents(self) -> List[Continent]:
        """
        Fetch all continents from the public GraphQL API.
        - Sends a GraphQL query to countries.trevorblades.com
        - Returns a list of Continent objects
        - Handles errors gracefully (returns empty list on failure)
        """
        # GraphQL query string (sent to external API)
        gql_query = "{ continents { code name } }"

        # Use async HTTP client with timeout
        async with httpx.AsyncClient(timeout=10.0) as client:
            try:
                # POST request to external GraphQL endpoint
                response = await client.post(
                    "https://countries.trevorblades.com/",
                    json={"query": gql_query}
                )
                # Raise HTTP errors (4xx, 5xx)
                response.raise_for_status()

                # Parse JSON response
                json_data = response.json()
                raw_continents = json_data.get("data", {}).get("continents", [])

                # Map raw dicts to Pydantic-like Strawberry types
                return [
                    Continent(code=c["code"], name=c["name"])
                    for c in raw_continents
                ]

            except Exception as e:
                # Log error (visible in Render logs)
                print(f"[ERROR] Failed to fetch continents: {e}")
                # Return empty list to avoid crashing GraphQL
                return []


# =============================================================================
# 3. GRAPHQL SCHEMA & ROUTER
# =============================================================================
# Create GraphQL schema from Query class
schema = strawberry.Schema(query=Query)

# Create FastAPI-compatible GraphQL router with GraphiQL UI
graphql_app = GraphQLRouter(
    schema,
    graphiql=True  # Enables interactive GraphQL playground at /graphql
)


# =============================================================================
# 4. FASTAPI APP SETUP
# =============================================================================
app = FastAPI(
    title="Continents GraphQL API",
    description="Minimal GraphQL service returning only continents",
    version="1.0.0",
    # Swagger UI (/docs) is disabled for this endpoint
)

# Mount GraphQL router
# include_in_schema=False → hides /graphql from OpenAPI (/docs, /openapi.json)
app.include_router(
    graphql_app,
    prefix="/graphql",
    include_in_schema=False
)

# Root endpoint — helpful message
@app.get("/")
def root():
    """
    Health check and documentation.
    Returns a JSON with usage instructions.
    """
    return {
        "message": "GraphQL API is running!",
        "playground": "/graphql",
        "example_query": "{ continents { code name } }",
        "docs": "Swagger UI is disabled — use GraphiQL at /graphql"
    }
