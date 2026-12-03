from my_project.airbnb.domain.base import BaseModel
from my_project.utils.extensions import db


class UserAccount(BaseModel):
    __tablename__ = "user_accounts"
    account_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False)
    iban = db.Column(db.String(34), nullable=False, unique=True)
    bank_name = db.Column(db.String(100), nullable=False)
    currency = db.Column(db.String(3), nullable=False, default="USD")
