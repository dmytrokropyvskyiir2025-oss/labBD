from my_project.airbnb.dao.base_dao import BaseDAO
from my_project.airbnb.domain.user_account import UserAccount


class UserAccountDAO(BaseDAO):
    model = UserAccount
