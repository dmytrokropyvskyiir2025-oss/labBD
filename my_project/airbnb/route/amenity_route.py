from flask import Blueprint

from my_project.airbnb.route.crud import register_crud
from my_project.airbnb.controller.amenity_controller import AmenityController

amenity_bp = Blueprint("amenity", __name__, url_prefix="/api/amenities")
amenity_controller = AmenityController()


def _register():
    bp, c = amenity_bp, amenity_controller
    register_crud(bp, c)
    bp.add_url_rule("/<int:item_id>/properties", "get_properties", c.get_properties)
    bp.add_url_rule("/with-properties", "get_all_with_properties", c.get_all_with_properties)


_register()
