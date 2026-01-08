from dataclasses import dataclass
from typing import Optional

@dataclass
class CommentModel:
    account_id: str
    task_id: str
    content: str
    created_at: Optional[str] = None
    updated_at: Optional[str] = None
    id: Optional[str] = None

    @classmethod
    def from_bson(cls, doc: dict):
        # Database (BSON) se data lekar Python Object banata hai
        return cls(
            id=str(doc.get("_id")),  # ID ko string mein convert kiya
            account_id=doc.get("account_id"),
            task_id=doc.get("task_id"),
            content=doc.get("content"),
            created_at=doc.get("created_at"),
            updated_at=doc.get("updated_at")
        )