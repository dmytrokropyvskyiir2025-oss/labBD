from flask import Blueprint

from my_project.airbnb.route.crud import register_crud
from my_project.airbnb.controller.country_controller import CountryController

country_bp = Blueprint("country", __name__, url_prefix="/api/countries")
country_controller = CountryController()


def _register():
    bp, c = country_bp, country_controller
    register_crud(bp, c)
    bp.add_url_rule("/<int:item_id>/users", "get_users", c.get_users)
    bp.add_url_rule("/with-users", "get_all_with_users", c.get_all_with_users)
    bp.add_url_rule("/<int:item_id>/cities", "get_cities", c.get_cities)
    bp.add_url_rule("/with-cities", "get_all_with_cities", c.get_all_with_cities)


_register()
