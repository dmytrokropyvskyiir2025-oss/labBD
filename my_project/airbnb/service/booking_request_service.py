from my_project.airbnb.dao.booking_request_dao import BookingRequestDAO
from my_project.airbnb.dao.payment_dao import PaymentDAO
from my_project.airbnb.dao.payout_dao import PayoutDAO
from my_project.airbnb.dao.review_dao import ReviewDAO
from my_project.airbnb.service.base_service import BaseService

from datetime import datetime

from my_project.airbnb.dao.property_dao import PropertyDAO
from my_project.utils.errors import ApiError

TRANSITIONS = {
    "PENDING": {"ACCEPTED", "DECLINED", "CANCELLED"},
    "ACCEPTED": {"CANCELLED", "COMPLETED"},
}


class BookingRequestService(BaseService):
    dao_class = BookingRequestDAO

    def __init__(self):
        super().__init__()
        self.payment_dao = PaymentDAO()
        self.payout_dao = PayoutDAO()
        self.review_dao = ReviewDAO()
        self.property_dao = PropertyDAO()

    def validate_create(self, fields):
        prop = self.property_dao.find_by_id(fields["property_id"])
        if prop is None:
            raise ApiError(400, "Property does not exist")
        if not prop.is_active:
            raise ApiError(409, "Property is not active")
        self._check_dates_and_guests(prop, fields["check_in"], fields["check_out"], fields["guests_count"])
        if fields["guest_id"] == prop.host_id:
            raise ApiError(400, "Host cannot book own property")
        self._check_overlap(prop.property_id, fields["check_in"], fields["check_out"])
        fields.setdefault("nightly_price", prop.price_per_night)

    def validate_update(self, obj, fields):
        prop_id = fields.get("property_id", obj.property_id)
        prop = self.property_dao.find_by_id(prop_id)
        if prop is None:
            raise ApiError(400, "Property does not exist")
        check_in = fields.get("check_in", obj.check_in)
        check_out = fields.get("check_out", obj.check_out)
        guests = fields.get("guests_count", obj.guests_count)
        self._check_dates_and_guests(prop, check_in, check_out, guests)

        new_status = fields.get("status", obj.status)
        if new_status != obj.status:
            if new_status not in TRANSITIONS.get(obj.status, set()):
                raise ApiError(409, f"Status change {obj.status} -> {new_status} is not allowed")
            if obj.status == "PENDING":
                fields["responded_at"] = datetime.now()
        if new_status in ("ACCEPTED", "COMPLETED") and any(
                k in fields for k in ("property_id", "check_in", "check_out", "status")):
            self._check_overlap(prop_id, check_in, check_out, except_id=obj.request_id)

    @staticmethod
    def _check_dates_and_guests(prop, check_in, check_out, guests):
        if check_out <= check_in:
            raise ApiError(400, "check_out must be later than check_in")
        if guests <= 0:
            raise ApiError(400, "guests_count must be positive")
        if guests > prop.max_guests:
            raise ApiError(400, f"Property allows at most {prop.max_guests} guests")

    def _check_overlap(self, property_id, check_in, check_out, except_id=None):
        if self.dao.find_overlapping(property_id, check_in, check_out, except_id):
            raise ApiError(409, "Property is already booked for these dates")

    def get_payments(self, item_id):
        self.get_by_id(item_id)
        return self.payment_dao.find_by(request_id=item_id)

    def get_all_with_payments(self):
        return [(parent, self.payment_dao.find_by(request_id=parent.request_id)) for parent in self.dao.find_all()]

    def get_payouts(self, item_id):
        self.get_by_id(item_id)
        return self.payout_dao.find_by(request_id=item_id)

    def get_all_with_payouts(self):
        return [(parent, self.payout_dao.find_by(request_id=parent.request_id)) for parent in self.dao.find_all()]

    def get_reviews(self, item_id):
        self.get_by_id(item_id)
        return self.review_dao.find_by(request_id=item_id)

    def get_all_with_reviews(self):
        return [(parent, self.review_dao.find_by(request_id=parent.request_id)) for parent in self.dao.find_all()]
