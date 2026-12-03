from my_project.airbnb.domain.base import BaseModel
from my_project.utils.extensions import db


class City(BaseModel):
    __tablename__ = "cities"
    city_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    country_id = db.Column(db.Integer, db.ForeignKey("countries.country_id"), nullable=False)
    name = db.Column(db.String(100), nullable=False)
