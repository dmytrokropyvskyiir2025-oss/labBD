from flask import Blueprint

from my_project.airbnb.route.crud import register_crud
from my_project.airbnb.controller.review_controller import ReviewController

review_bp = Blueprint("review", __name__, url_prefix="/api/reviews")
review_controller = ReviewController()


def _register():
    bp, c = review_bp, review_controller
    register_crud(bp, c)


_register()
