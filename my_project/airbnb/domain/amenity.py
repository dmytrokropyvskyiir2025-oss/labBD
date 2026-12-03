from my_project.airbnb.domain.base import BaseModel
from my_project.utils.extensions import db
from my_project.airbnb.domain.property_amenities import property_amenities


class Amenity(BaseModel):
    __tablename__ = "amenities"
    amenity_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(80), nullable=False, unique=True)

    properties = db.relationship("Property", secondary=property_amenities,
                                 back_populates="amenities", order_by="Property.property_id")
