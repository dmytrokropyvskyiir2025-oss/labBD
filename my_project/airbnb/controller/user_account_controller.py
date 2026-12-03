from my_project.airbnb.controller.base_controller import BaseController
from my_project.airbnb.service.user_account_service import UserAccountService


class UserAccountController(BaseController):
    service_class = UserAccountService
