from my_project.airbnb.dao.property_dao import PropertyDAO
from my_project.airbnb.dao.property_type_dao import PropertyTypeDAO
from my_project.airbnb.service.base_service import BaseService


class PropertyTypeService(BaseService):
    dao_class = PropertyTypeDAO

    def __init__(self):
        super().__init__()
        self.property_dao = PropertyDAO()

    def get_properties(self, item_id):
        self.get_by_id(item_id)
        return self.property_dao.find_by(type_id=item_id)

    def get_all_with_properties(self):
        return [(parent, self.property_dao.find_by(type_id=parent.type_id)) for parent in self.dao.find_all()]
