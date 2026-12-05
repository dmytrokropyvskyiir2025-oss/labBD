from my_project.airbnb.domain.base import BaseModel
from my_project.utils.extensions import db


class Inspection(BaseModel):
    __tablename__ = "inspections"
    inspection_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    property_id = db.Column(db.Integer, nullable=False)
    inspector_name = db.Column(db.String(100), nullable=False)
    code = db.Column(db.String(8), nullable=False)
    score = db.Column(db.Integer, nullable=False)
    inspected_at = db.Column(db.DateTime, nullable=False, server_default=db.func.current_timestamp())
