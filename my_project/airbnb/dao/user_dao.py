from my_project.airbnb.dao.base_dao import BaseDAO
from my_project.airbnb.domain.user import User


class UserDAO(BaseDAO):
    model = User
