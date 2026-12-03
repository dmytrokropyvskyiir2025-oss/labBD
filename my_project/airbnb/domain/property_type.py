from my_project.airbnb.domain.base import BaseModel
from my_project.utils.extensions import db


class PropertyType(BaseModel):
    __tablename__ = "property_types"
    type_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(50), nullable=False, unique=True)
