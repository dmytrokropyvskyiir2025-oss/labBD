from my_project.airbnb.domain.base import BaseModel
from my_project.utils.extensions import db


class User(BaseModel):
    __tablename__ = "users"
    hidden_fields = ("password_hash",)

    user_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    email = db.Column(db.String(255), nullable=False, unique=True)
    password_hash = db.Column(db.String(255), nullable=False)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=True)
    date_of_birth = db.Column(db.Date, nullable=True)
    country_id = db.Column(db.Integer, db.ForeignKey("countries.country_id"), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, server_default=db.func.current_timestamp())
