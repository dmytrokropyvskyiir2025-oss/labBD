from my_project.airbnb.dao.base_dao import BaseDAO
from my_project.airbnb.domain.payment import Payment


class PaymentDAO(BaseDAO):
    model = Payment
