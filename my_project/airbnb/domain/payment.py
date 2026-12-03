from my_project.airbnb.domain.base import BaseModel
from my_project.utils.extensions import db


class Payment(BaseModel):
    __tablename__ = "payments"
    payment_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    request_id = db.Column(db.Integer, db.ForeignKey("booking_requests.request_id"), nullable=False)
    from_account_id = db.Column(db.Integer, db.ForeignKey("user_accounts.account_id"), nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    status = db.Column(db.Enum("PENDING", "SUCCEEDED", "FAILED", "REFUNDED"),
                       nullable=False, default="PENDING")
    transaction_ref = db.Column(db.String(40), nullable=False, unique=True)
    paid_at = db.Column(db.DateTime, nullable=True)
