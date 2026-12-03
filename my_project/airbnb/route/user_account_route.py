from flask import Blueprint

from my_project.airbnb.route.crud import register_crud
from my_project.airbnb.controller.user_account_controller import UserAccountController

user_account_bp = Blueprint("user_account", __name__, url_prefix="/api/user-accounts")
user_account_controller = UserAccountController()


def _register():
    bp, c = user_account_bp, user_account_controller
    register_crud(bp, c)


_register()
