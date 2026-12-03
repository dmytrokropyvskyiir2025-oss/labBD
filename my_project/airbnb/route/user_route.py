from flask import Blueprint

from my_project.airbnb.route.crud import register_crud
from my_project.airbnb.controller.user_controller import UserController

user_bp = Blueprint("user", __name__, url_prefix="/api/users")
user_controller = UserController()


def _register():
    bp, c = user_bp, user_controller
    register_crud(bp, c)
    bp.add_url_rule("/<int:item_id>/hosted-properties", "get_hosted_properties", c.get_hosted_properties)
    bp.add_url_rule("/with-hosted-properties", "get_all_with_hosted_properties", c.get_all_with_hosted_properties)
    bp.add_url_rule("/<int:item_id>/accounts", "get_accounts", c.get_accounts)
    bp.add_url_rule("/with-accounts", "get_all_with_accounts", c.get_all_with_accounts)
    bp.add_url_rule("/<int:item_id>/bookings", "get_bookings", c.get_bookings)
    bp.add_url_rule("/with-bookings", "get_all_with_bookings", c.get_all_with_bookings)


_register()
