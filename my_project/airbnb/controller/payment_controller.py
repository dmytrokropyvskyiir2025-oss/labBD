from my_project.airbnb.controller.base_controller import BaseController
from my_project.airbnb.service.payment_service import PaymentService


class PaymentController(BaseController):
    service_class = PaymentService
