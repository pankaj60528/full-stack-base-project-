from modules.application.errors import AppError

class CommentBadRequestError(AppError):
    def __init__(self, message: str):
        super().__init__(message, 400)

class CommentNotFoundError(AppError):
    def __init__(self, message: str = "Comment not found"):
        super().__init__(message, 404)