from my_project.airbnb.domain.base import BaseModel
from my_project.utils.extensions import db
from my_project.airbnb.domain.property_amenities import property_amenities


class Property(BaseModel):
    __tablename__ = "properties"
    property_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    host_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False)
    type_id = db.Column(db.Integer, db.ForeignKey("property_types.type_id"), nullable=False)
    city_id = db.Column(db.Integer, db.ForeignKey("cities.city_id"), nullable=False)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=True)
    address = db.Column(db.String(200), nullable=False)
    price_per_night = db.Column(db.Numeric(10, 2), nullable=False)
    max_guests = db.Column(db.Integer, nullable=False)
    bedrooms = db.Column(db.Integer, nullable=False, default=1)
    bathrooms = db.Column(db.Integer, nullable=False, default=1)
    is_active = db.Column(db.Boolean, nullable=False, default=True)
    created_at = db.Column(db.DateTime, nullable=False, server_default=db.func.current_timestamp())

    amenities = db.relationship("Amenity", secondary=property_amenities,
                                back_populates="properties", order_by="Amenity.amenity_id")
