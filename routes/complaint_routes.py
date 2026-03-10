from controllers.complaint_controller import submit_complaint, view_user_complaints
from middleware.auth_middleware import jwt_required_custom
from flask import Blueprint

complaint_bp = Blueprint("complaints", __name__)

complaint_bp.route("/submit_complaint", methods=["POST"])(
    jwt_required_custom(submit_complaint)
)

complaint_bp.route("/my_complaints", methods=["GET"])(
    jwt_required_custom(view_user_complaints)
)