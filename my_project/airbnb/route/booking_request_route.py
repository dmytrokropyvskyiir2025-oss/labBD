from flask import Blueprint

from my_project.airbnb.route.crud import register_crud
from my_project.airbnb.controller.booking_request_controller import BookingRequestController

booking_request_bp = Blueprint("booking_request", __name__, url_prefix="/api/booking-requests")
booking_request_controller = BookingRequestController()


def _register():
    bp, c = booking_request_bp, booking_request_controller
    register_crud(bp, c)
    bp.add_url_rule("/<int:item_id>/payments", "get_payments", c.get_payments)
    bp.add_url_rule("/with-payments", "get_all_with_payments", c.get_all_with_payments)
    bp.add_url_rule("/<int:item_id>/payouts", "get_payouts", c.get_payouts)
    bp.add_url_rule("/with-payouts", "get_all_with_payouts", c.get_all_with_payouts)
    bp.add_url_rule("/<int:item_id>/reviews", "get_reviews", c.get_reviews)
    bp.add_url_rule("/with-reviews", "get_all_with_reviews", c.get_all_with_reviews)


_register()
