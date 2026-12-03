from my_project.airbnb.dao.payment_dao import PaymentDAO
from my_project.airbnb.service.base_service import BaseService

from datetime import datetime

from my_project.utils.errors import ApiError


class PaymentService(BaseService):
    dao_class = PaymentDAO

    def validate_create(self, fields):
        if fields["amount"] <= 0:
            raise ApiError(400, "amount must be positive")
        if fields.get("status") == "SUCCEEDED" and not fields.get("paid_at"):
            fields["paid_at"] = datetime.now()

    def validate_update(self, obj, fields):
        if "amount" in fields and fields["amount"] <= 0:
            raise ApiError(400, "amount must be positive")
        if fields.get("status") == "SUCCEEDED" and not (fields.get("paid_at") or obj.paid_at):
            fields["paid_at"] = datetime.now()
