from my_project.airbnb.dao.base_dao import BaseDAO
from my_project.airbnb.domain.review import Review


class ReviewDAO(BaseDAO):
    model = Review
