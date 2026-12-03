from my_project.airbnb.domain.base import BaseModel
from my_project.utils.extensions import db


class BookingRequest(BaseModel):
    __tablename__ = "booking_requests"
    optional_fields = ("nightly_price",)

    request_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    property_id = db.Column(db.Integer, db.ForeignKey("properties.property_id"), nullable=False)
    guest_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False)
    check_in = db.Column(db.Date, nullable=False)
    check_out = db.Column(db.Date, nullable=False)
    guests_count = db.Column(db.Integer, nullable=False)
    nightly_price = db.Column(db.Numeric(10, 2), nullable=False)
    status = db.Column(db.Enum("PENDING", "ACCEPTED", "DECLINED", "CANCELLED", "COMPLETED"),
                       nullable=False, default="PENDING")
    created_at = db.Column(db.DateTime, nullable=False, server_default=db.func.current_timestamp())
    responded_at = db.Column(db.DateTime, nullable=True)
