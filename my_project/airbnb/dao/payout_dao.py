from my_project.airbnb.dao.base_dao import BaseDAO
from my_project.airbnb.domain.payout import Payout


class PayoutDAO(BaseDAO):
    model = Payout
