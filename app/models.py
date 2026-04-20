from sqlalchemy import Column, Integer, String, Boolean, Text
from app.database import Base

class Recipe(Base):
    __tablename__ = "recipes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    is_vegetarian = Column(Boolean, default=False)
    servings = Column(Integer)
    ingredients = Column(Text)  # Stored as a comma-separated string
    instructions = Column(Text)