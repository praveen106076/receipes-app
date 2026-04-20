# Recipe Management API

A production-ready REST API built with FastAPI and SQLAlchemy to manage and filter favorite recipes.

## Architectural Choices
- **Framework**: FastAPI (chosen for performance and automatic OpenAPI documentation).
- **ORM**: SQLAlchemy for database-agnostic data mapping.
- **Database**: SQLite (standalone persistence).
- **Validation**: Pydantic models for strict data type enforcement.
- **Structure**: Layered architecture (Routes -> CRUD logic -> Database Models).

## How to Run
1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt

2. Start the Server:

Bash
uvicorn app.main:app --reload
Access API Docs:
Open http://127.0.0.1:8000/docs in your browser.

Bash
python -m pytest

### 3. Verify the Search Logic
In the `/docs` page, try the **GET** `/recipes/` endpoint with these parameters to ensure your logic handles the assignment examples:
* **Vegetarian search**: Set `vegetarian` to `true`.
* **Ingredient search**: Set `include_ing` to `potatoes`.
* **Exclusion search**: Set `exclude_ing` to `salmon`.