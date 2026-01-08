from flask import Blueprint
from modules.comment.rest_api.comment_view import CommentView, CommentDetailView

comment_bp = Blueprint("comment", __name__)

# URL: /api/tasks/<task_id>/comments
comment_view = CommentView.as_view("comment_view")
comment_bp.add_url_rule(
    "/tasks/<task_id>/comments", 
    view_func=comment_view, 
    methods=["POST", "GET"]
)

# URL: /api/comments/<comment_id>
comment_detail_view = CommentDetailView.as_view("comment_detail_view")
comment_bp.add_url_rule(
    "/comments/<comment_id>", 
    view_func=comment_detail_view, 
    methods=["PATCH", "DELETE"]
)