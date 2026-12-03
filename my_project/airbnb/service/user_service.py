from my_project.airbnb.dao.booking_request_dao import BookingRequestDAO
from my_project.airbnb.dao.property_dao import PropertyDAO
from my_project.airbnb.dao.user_account_dao import UserAccountDAO
from my_project.airbnb.dao.user_dao import UserDAO
from my_project.airbnb.service.base_service import BaseService


class UserService(BaseService):
    dao_class = UserDAO

    def __init__(self):
        super().__init__()
        self.property_dao = PropertyDAO()
        self.user_account_dao = UserAccountDAO()
        self.booking_request_dao = BookingRequestDAO()

    def get_hosted_properties(self, item_id):
        self.get_by_id(item_id)
        return self.property_dao.find_by(host_id=item_id)

    def get_all_with_hosted_properties(self):
        return [(parent, self.property_dao.find_by(host_id=parent.user_id)) for parent in self.dao.find_all()]

    def get_accounts(self, item_id):
        self.get_by_id(item_id)
        return self.user_account_dao.find_by(user_id=item_id)

    def get_all_with_accounts(self):
        return [(parent, self.user_account_dao.find_by(user_id=parent.user_id)) for parent in self.dao.find_all()]

    def get_bookings(self, item_id):
        self.get_by_id(item_id)
        return self.booking_request_dao.find_by(guest_id=item_id)

    def get_all_with_bookings(self):
        return [(parent, self.booking_request_dao.find_by(guest_id=parent.user_id)) for parent in self.dao.find_all()]
