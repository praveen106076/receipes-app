from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app import crud, models, schemas, database

# Initialize database tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Recipe Management API")

@app.post("/recipes/", response_model=schemas.Recipe)
def create_recipe(recipe: schemas.RecipeCreate, db: Session = Depends(database.get_db)):
    return crud.create_recipe(db=db, recipe=recipe)

@app.get("/recipes/", response_model=list[schemas.Recipe])
def read_recipes(
    vegetarian: bool = Query(None),
    servings: int = Query(None),
    include_ing: str = Query(None),
    exclude_ing: str = Query(None),
    search: str = Query(None),
    db: Session = Depends(database.get_db)
):
    return crud.get_recipes(db, vegetarian, servings, include_ing, exclude_ing, search)

@app.put("/recipes/{recipe_id}", response_model=schemas.Recipe)
def update_recipe(recipe_id: int, recipe: schemas.RecipeCreate, db: Session = Depends(database.get_db)):
    db_recipe = crud.update_recipe(db, recipe_id, recipe)
    if not db_recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return db_recipe

@app.delete("/recipes/{recipe_id}")
def delete_recipe(recipe_id: int, db: Session = Depends(database.get_db)):
    if not crud.delete_recipe(db, recipe_id):
        raise HTTPException(status_code=404, detail="Recipe not found")
    return {"message": "Recipe deleted successfully"}