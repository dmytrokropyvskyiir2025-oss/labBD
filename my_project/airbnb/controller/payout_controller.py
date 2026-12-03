from my_project.airbnb.controller.base_controller import BaseController
from my_project.airbnb.service.payout_service import PayoutService


class PayoutController(BaseController):
    service_class = PayoutService
