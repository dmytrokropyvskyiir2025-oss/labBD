from my_project.utils.extensions import db


class BaseDAO:

    model = None

    def _pk(self):
        return list(self.model.__table__.primary_key.columns)[0]

    def find_all(self):
        return self.model.query.order_by(self._pk()).all()

    def find_by_id(self, item_id):
        return db.session.get(self.model, item_id)

    def find_by(self, **filters):
        return self.model.query.filter_by(**filters).order_by(self._pk()).all()

    def create(self, **fields):
        obj = self.model(**fields)
        db.session.add(obj)
        db.session.flush()
        return obj

    def update(self, obj, fields):
        for key, value in fields.items():
            setattr(obj, key, value)
        db.session.flush()
        return obj

    def delete(self, obj):
        db.session.delete(obj)
        db.session.flush()
