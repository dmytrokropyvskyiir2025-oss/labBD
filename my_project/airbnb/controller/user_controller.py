from flask import jsonify
from my_project.airbnb.controller.base_controller import dtos, nest
from my_project.airbnb.controller.base_controller import BaseController
from my_project.airbnb.service.user_service import UserService


class UserController(BaseController):
    service_class = UserService

    def get_hosted_properties(self, item_id):
        return jsonify(dtos(self.service.get_hosted_properties(item_id)))

    def get_all_with_hosted_properties(self):
        return jsonify(nest(self.service.get_all_with_hosted_properties(), "hosted_properties"))

    def get_accounts(self, item_id):
        return jsonify(dtos(self.service.get_accounts(item_id)))

    def get_all_with_accounts(self):
        return jsonify(nest(self.service.get_all_with_accounts(), "accounts"))

    def get_bookings(self, item_id):
        return jsonify(dtos(self.service.get_bookings(item_id)))

    def get_all_with_bookings(self):
        return jsonify(nest(self.service.get_all_with_bookings(), "bookings"))
