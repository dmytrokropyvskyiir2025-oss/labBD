from flask import Blueprint

from my_project.airbnb.route.crud import register_crud
from my_project.airbnb.controller.property_controller import PropertyController

property_bp = Blueprint("property", __name__, url_prefix="/api/properties")
property_controller = PropertyController()


def _register():
    bp, c = property_bp, property_controller
    register_crud(bp, c)
    bp.add_url_rule("/<int:item_id>/photos", "get_photos", c.get_photos)
    bp.add_url_rule("/with-photos", "get_all_with_photos", c.get_all_with_photos)
    bp.add_url_rule("/<int:item_id>/booking-requests", "get_booking_requests", c.get_booking_requests)
    bp.add_url_rule("/with-booking-requests", "get_all_with_booking_requests", c.get_all_with_booking_requests)
    bp.add_url_rule("/<int:item_id>/inspections", "get_inspections", c.get_inspections)
    bp.add_url_rule("/with-inspections", "get_all_with_inspections", c.get_all_with_inspections)
    bp.add_url_rule("/<int:item_id>/amenities", "get_amenities", c.get_amenities)
    bp.add_url_rule("/with-amenities", "get_all_with_amenities", c.get_all_with_amenities)
    bp.add_url_rule("/<int:item_id>/amenities/<int:amenity_id>", "add_amenity",
                    c.add_amenity, methods=["POST"])
    bp.add_url_rule("/<int:item_id>/amenities/<int:amenity_id>", "remove_amenity",
                    c.remove_amenity, methods=["DELETE"])


_register()
