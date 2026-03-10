from flask import Blueprint
from controllers.admin_controller import (
    create_admin,
    view_all_complaints,
    update_complaint_status
)

from middleware.auth_middleware import admin_required

admin_bp = Blueprint("admin", __name__)


admin_bp.route("/admin/create", methods=["POST"])(admin_required(create_admin))

admin_bp.route("/admin/complaints", methods=["GET"])(
    admin_required(view_all_complaints)
)

admin_bp.route("/admin/update_status/<int:id>", methods=["PUT"])(
    admin_required(update_complaint_status)
)