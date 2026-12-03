from flask import jsonify
from werkzeug.exceptions import HTTPException


class ApiError(Exception):

    def __init__(self, status_code, message):
        super().__init__(message)
        self.status_code = status_code
        self.message = message


def translate_integrity_error(err):
    code = err.orig.args[0] if getattr(err, "orig", None) and err.orig.args else None
    text = str(err.orig.args[1]) if code is not None and len(err.orig.args) > 1 else str(err)
    if code == 1062:
        return ApiError(409, f"Duplicate value violates a unique constraint: {text}")
    if code == 1451:
        return ApiError(409, "Cannot delete or update: record is referenced by other records")
    if code == 1452:
        return ApiError(400, "Referenced record does not exist (foreign key violation)")
    if code in (3819, 4025):
        return ApiError(400, f"Check constraint violated: {text}")
    return ApiError(400, f"Database error: {text}")


def register_error_handlers(app):
    @app.errorhandler(ApiError)
    def handle_api_error(e):
        return jsonify({"error": e.message}), e.status_code

    @app.errorhandler(HTTPException)
    def handle_http_error(e):
        return jsonify({"error": e.description}), e.code

    @app.errorhandler(Exception)
    def handle_unexpected(e):
        app.logger.exception(e)
        return jsonify({"error": "Internal server error"}), 500
