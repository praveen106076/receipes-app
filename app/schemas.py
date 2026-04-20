from pydantic import BaseModel
from typing import Optional

class RecipeBase(BaseModel):
    title: str
    is_vegetarian: bool
    servings: int
    ingredients: str
    instructions: str

class RecipeCreate(RecipeBase):
    pass

class Recipe(RecipeBase):
    id: int

    class Config:
        from_attributes = True