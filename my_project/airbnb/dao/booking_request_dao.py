from my_project.airbnb.dao.base_dao import BaseDAO
from my_project.airbnb.domain.booking_request import BookingRequest


class BookingRequestDAO(BaseDAO):
    model = BookingRequest

    def find_overlapping(self, property_id, check_in, check_out, except_id=None):
        q = BookingRequest.query.filter(
            BookingRequest.property_id == property_id,
            BookingRequest.status.in_(("ACCEPTED", "COMPLETED")),
            BookingRequest.check_in < check_out,
            BookingRequest.check_out > check_in,
        )
        if except_id is not None:
            q = q.filter(BookingRequest.request_id != except_id)
        return q.all()
