from my_project.airbnb.domain.base import BaseModel
from my_project.utils.extensions import db


class Country(BaseModel):
    __tablename__ = "countries"
    country_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    iso_code = db.Column(db.String(2), nullable=False, unique=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
