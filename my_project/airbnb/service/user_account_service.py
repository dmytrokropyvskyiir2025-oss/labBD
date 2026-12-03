from my_project.airbnb.dao.user_account_dao import UserAccountDAO
from my_project.airbnb.service.base_service import BaseService


class UserAccountService(BaseService):
    dao_class = UserAccountDAO
