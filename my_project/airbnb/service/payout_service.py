from my_project.airbnb.dao.payout_dao import PayoutDAO
from my_project.airbnb.service.base_service import BaseService

from datetime import datetime


class PayoutService(BaseService):
    dao_class = PayoutDAO

    def validate_create(self, fields):
        if fields.get("status") == "PAID" and not fields.get("paid_at"):
            fields["paid_at"] = datetime.now()

    def validate_update(self, obj, fields):
        if fields.get("status") == "PAID" and not (fields.get("paid_at") or obj.paid_at):
            fields["paid_at"] = datetime.now()
