from flask import Blueprint

from my_project.airbnb.route.crud import register_crud
from my_project.airbnb.controller.property_type_controller import PropertyTypeController

property_type_bp = Blueprint("property_type", __name__, url_prefix="/api/property-types")
property_type_controller = PropertyTypeController()


def _register():
    bp, c = property_type_bp, property_type_controller
    register_crud(bp, c)
    bp.add_url_rule("/<int:item_id>/properties", "get_properties", c.get_properties)
    bp.add_url_rule("/with-properties", "get_all_with_properties", c.get_all_with_properties)


_register()
