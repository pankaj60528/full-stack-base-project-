from dataclasses import dataclass

@dataclass
class CreateCommentParams:
    account_id: str
    task_id: str
    content: str

@dataclass
class UpdateCommentParams:
    account_id: str
    comment_id: str
    content: str

@dataclass
class DeleteCommentParams:
    account_id: str
    comment_id: str

@dataclass
class GetTaskCommentsParams:
    account_id: str
    task_id: str