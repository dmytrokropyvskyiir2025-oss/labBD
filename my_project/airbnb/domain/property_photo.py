from my_project.airbnb.domain.base import BaseModel
from my_project.utils.extensions import db


class PropertyPhoto(BaseModel):
    __tablename__ = "property_photos"
    photo_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    property_id = db.Column(db.Integer, db.ForeignKey("properties.property_id"), nullable=False)
    url = db.Column(db.String(255), nullable=False)
    caption = db.Column(db.String(150), nullable=True)
    sort_order = db.Column(db.Integer, nullable=False, default=1)
    is_cover = db.Column(db.Boolean, nullable=False, default=False)
