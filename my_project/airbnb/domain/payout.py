from my_project.airbnb.domain.base import BaseModel
from my_project.utils.extensions import db


class Payout(BaseModel):
    __tablename__ = "payouts"
    payout_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    request_id = db.Column(db.Integer, db.ForeignKey("booking_requests.request_id"),
                           nullable=False, unique=True)
    to_account_id = db.Column(db.Integer, db.ForeignKey("user_accounts.account_id"), nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    service_fee = db.Column(db.Numeric(10, 2), nullable=False)
    status = db.Column(db.Enum("SCHEDULED", "PAID", "FAILED"), nullable=False, default="SCHEDULED")
    paid_at = db.Column(db.DateTime, nullable=True)
