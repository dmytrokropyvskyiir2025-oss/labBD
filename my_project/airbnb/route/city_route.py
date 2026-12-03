from flask import Blueprint

from my_project.airbnb.route.crud import register_crud
from my_project.airbnb.controller.city_controller import CityController

city_bp = Blueprint("city", __name__, url_prefix="/api/cities")
city_controller = CityController()


def _register():
    bp, c = city_bp, city_controller
    register_crud(bp, c)
    bp.add_url_rule("/<int:item_id>/properties", "get_properties", c.get_properties)
    bp.add_url_rule("/with-properties", "get_all_with_properties", c.get_all_with_properties)


_register()
