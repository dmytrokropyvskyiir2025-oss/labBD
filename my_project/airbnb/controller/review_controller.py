from my_project.airbnb.controller.base_controller import BaseController
from my_project.airbnb.service.review_service import ReviewService


class ReviewController(BaseController):
    service_class = ReviewService
