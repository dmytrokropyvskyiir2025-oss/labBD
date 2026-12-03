from flask import Blueprint

from my_project.airbnb.route.crud import register_crud
from my_project.airbnb.controller.payment_controller import PaymentController

payment_bp = Blueprint("payment", __name__, url_prefix="/api/payments")
payment_controller = PaymentController()


def _register():
    bp, c = payment_bp, payment_controller
    register_crud(bp, c)


_register()
