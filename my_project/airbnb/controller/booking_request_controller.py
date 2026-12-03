from flask import jsonify
from my_project.airbnb.controller.base_controller import dtos, nest
from my_project.airbnb.controller.base_controller import BaseController
from my_project.airbnb.service.booking_request_service import BookingRequestService


class BookingRequestController(BaseController):
    service_class = BookingRequestService

    def get_payments(self, item_id):
        return jsonify(dtos(self.service.get_payments(item_id)))

    def get_all_with_payments(self):
        return jsonify(nest(self.service.get_all_with_payments(), "payments"))

    def get_payouts(self, item_id):
        return jsonify(dtos(self.service.get_payouts(item_id)))

    def get_all_with_payouts(self):
        return jsonify(nest(self.service.get_all_with_payouts(), "payouts"))

    def get_reviews(self, item_id):
        return jsonify(dtos(self.service.get_reviews(item_id)))

    def get_all_with_reviews(self):
        return jsonify(nest(self.service.get_all_with_reviews(), "reviews"))
