from flask import jsonify, request

from my_project.utils.errors import ApiError


def dtos(objects):
    return [o.put_into_dto() for o in objects]


def nest(pairs, key):
    return [{**parent.put_into_dto(), key: dtos(children)} for parent, children in pairs]


class BaseController:

    service_class = None

    def __init__(self):
        self.service = self.service_class()

    @staticmethod
    def json_body():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            raise ApiError(400, "Request body must be a JSON object")
        return data

    def get_all(self):
        return jsonify(dtos(self.service.get_all(request.args)))

    def get_one(self, item_id):
        return jsonify(self.service.get_by_id(item_id).put_into_dto())

    def create(self):
        obj = self.service.create(self.json_body())
        return jsonify(obj.put_into_dto()), 201

    def update(self, item_id):
        obj = self.service.update(item_id, self.json_body())
        return jsonify(obj.put_into_dto())

    def delete(self, item_id):
        self.service.delete(item_id)
        return jsonify({"message": f"Record {item_id} deleted"})
