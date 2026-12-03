from my_project.airbnb.dao.review_dao import ReviewDAO
from my_project.airbnb.service.base_service import BaseService

from my_project.airbnb.dao.booking_request_dao import BookingRequestDAO
from my_project.utils.errors import ApiError


class ReviewService(BaseService):
    dao_class = ReviewDAO

    def __init__(self):
        super().__init__()
        self.booking_dao = BookingRequestDAO()

    def validate_create(self, fields):
        if not 1 <= fields["rating"] <= 5:
            raise ApiError(400, "rating must be between 1 and 5")
        booking = self.booking_dao.find_by_id(fields["request_id"])
        if booking is None:
            raise ApiError(400, "Booking request does not exist")
        if booking.status != "COMPLETED":
            raise ApiError(409, "Only completed bookings can be reviewed")

    def validate_update(self, obj, fields):
        if "rating" in fields and not 1 <= fields["rating"] <= 5:
            raise ApiError(400, "rating must be between 1 and 5")
