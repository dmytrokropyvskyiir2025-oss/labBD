from flask import Blueprint

from my_project.airbnb.route.crud import register_crud
from my_project.airbnb.controller.payout_controller import PayoutController

payout_bp = Blueprint("payout", __name__, url_prefix="/api/payouts")
payout_controller = PayoutController()


def _register():
    bp, c = payout_bp, payout_controller
    register_crud(bp, c)


_register()
