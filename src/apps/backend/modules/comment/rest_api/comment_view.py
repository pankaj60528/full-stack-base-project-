from dataclasses import asdict
from flask import jsonify, request
from flask.typing import ResponseReturnValue
from flask.views import MethodView
# Middleware hata diya hai taaki testing aasan ho sake
from modules.comment.errors import CommentBadRequestError
from modules.comment.comment_service import CommentService
from modules.comment.types import CreateCommentParams, UpdateCommentParams, DeleteCommentParams, GetTaskCommentsParams

class CommentView(MethodView):
    # @access_auth_middleware  <-- Hata diya
    def post(self, task_id: str) -> ResponseReturnValue:
        # Add a new comment to a task
        request_data = request.get_json()
        if not request_data or not request_data.get("content"):
            raise CommentBadRequestError("Content is required")

        # Testing ke liye hum fake User ID use kar rahe hain
        account_id = "user_1" 

        params = CreateCommentParams(account_id=account_id, task_id=task_id, content=request_data["content"])        
        created_comment = CommentService.create_comment(params)
        return jsonify(asdict(created_comment)), 201

    # @access_auth_middleware <-- Hata diya
    def get(self, task_id: str) -> ResponseReturnValue:
        # Get all comments for a task
        account_id = "user_1" 
        
        params = GetTaskCommentsParams(account_id=account_id, task_id=task_id)
        comments = CommentService.get_comments_by_task(params)
        return jsonify([asdict(c) for c in comments]), 200

class CommentDetailView(MethodView):
    # @access_auth_middleware <-- Hata diya
    def patch(self, comment_id: str) -> ResponseReturnValue:
        # Edit a comment
        request_data = request.get_json()
        if not request_data or not request_data.get("content"):
            raise CommentBadRequestError("Content is required")

        account_id = "user_1" 

        params = UpdateCommentParams(account_id=account_id, comment_id=comment_id, content=request_data["content"]) 
        updated_comment = CommentService.update_comment(params)
        return jsonify(asdict(updated_comment)), 200

    # @access_auth_middleware <-- Hata diya
    def delete(self, comment_id: str) -> ResponseReturnValue:
        # Delete a comment
        account_id = "user_1" 
        
        params = DeleteCommentParams(account_id=account_id, comment_id=comment_id)
        CommentService.delete_comment(params)
        return "", 204