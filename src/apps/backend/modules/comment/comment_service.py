from typing import List
from dataclasses import asdict
from modules.comment.internal.store.comment_model import CommentModel
from modules.comment.types import CreateCommentParams, UpdateCommentParams, DeleteCommentParams, GetTaskCommentsParams
from modules.comment.errors import CommentNotFoundError
from modules.comment.internal.store.comment_repository import CommentRepository

class CommentService:
    repository = CommentRepository()

    @classmethod
    def create_comment(cls, params: CreateCommentParams) -> CommentModel:
        comment = CommentModel(
            account_id=params.account_id,
            task_id=params.task_id,
            content=params.content
        )
        return cls.repository.create(comment)

    @classmethod
    def get_comments_by_task(cls, params: GetTaskCommentsParams) -> List[CommentModel]:
        return cls.repository.find({"task_id": params.task_id, "account_id": params.account_id})

    @classmethod
    def update_comment(cls, params: UpdateCommentParams) -> CommentModel:
        comment = cls.repository.get(params.comment_id)
        if not comment or comment.account_id != params.account_id:
            raise CommentNotFoundError()
        
        comment.content = params.content
        return cls.repository.update(comment)

    @classmethod
    def delete_comment(cls, params: DeleteCommentParams):
        comment = cls.repository.get(params.comment_id)
        if not comment or comment.account_id != params.account_id:
            raise CommentNotFoundError()
        
        cls.repository.delete(params.comment_id)