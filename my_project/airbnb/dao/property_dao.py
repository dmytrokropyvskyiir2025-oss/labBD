from my_project.airbnb.dao.base_dao import BaseDAO
from my_project.airbnb.domain.property import Property


class PropertyDAO(BaseDAO):
    model = Property

    def search(self, city_id=None, type_id=None, host_id=None,
               min_price=None, max_price=None, is_active=None):
        q = Property.query
        if city_id is not None:
            q = q.filter(Property.city_id == city_id)
        if type_id is not None:
            q = q.filter(Property.type_id == type_id)
        if host_id is not None:
            q = q.filter(Property.host_id == host_id)
        if min_price is not None:
            q = q.filter(Property.price_per_night >= min_price)
        if max_price is not None:
            q = q.filter(Property.price_per_night <= max_price)
        if is_active is not None:
            q = q.filter(Property.is_active == is_active)
        return q.order_by(Property.property_id).all()
