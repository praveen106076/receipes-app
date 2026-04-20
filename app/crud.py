from sqlalchemy.orm import Session
from app import models, schemas


def get_recipes(db: Session, vegetarian: bool = None, servings: int = None,
                include_ing: str = None, exclude_ing: str = None, search: str = None):
    query = db.query(models.Recipe)

    if vegetarian is not None:
        query = query.filter(models.Recipe.is_vegetarian == vegetarian)
    if servings is not None:
        query = query.filter(models.Recipe.servings == servings)
    if include_ing:
        query = query.filter(models.Recipe.ingredients.contains(include_ing))
    if exclude_ing:
        query = query.filter(~models.Recipe.ingredients.contains(exclude_ing))
    if search:
        query = query.filter(models.Recipe.instructions.contains(search))

    return query.all()


def create_recipe(db: Session, recipe: schemas.RecipeCreate):
    db_recipe = models.Recipe(**recipe.dict())
    db.add(db_recipe)
    db.commit()
    db.refresh(db_recipe)
    return db_recipe


def delete_recipe(db: Session, recipe_id: int):
    db_recipe = db.query(models.Recipe).filter(models.Recipe.id == recipe_id).first()
    if db_recipe:
        db.delete(db_recipe)
        db.commit()
    return db_recipe


def update_recipe(db: Session, recipe_id: int, recipe_update: schemas.RecipeCreate):
    db_recipe = db.query(models.Recipe).filter(models.Recipe.id == recipe_id).first()
    if db_recipe:
        for key, value in recipe_update.dict().items():
            setattr(db_recipe, key, value)
        db.commit()
        db.refresh(db_recipe)
    return db_recipe