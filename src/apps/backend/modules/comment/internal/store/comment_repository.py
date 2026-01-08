from typing import List, Optional
from bson import ObjectId
from modules.application.repository import ApplicationRepository
from modules.comment.internal.store.comment_model import CommentModel

class CommentRepository(ApplicationRepository):
    # FIX: Yahan se '@property' aur 'def' hata kar seedha variable bana diya
    collection_name = "comments"

    def create(self, comment: CommentModel) -> CommentModel:
        data = {
            "account_id": comment.account_id,
            "task_id": comment.task_id,
            "content": comment.content,
            "created_at": comment.created_at,
            "updated_at": comment.updated_at
        }
        result = self.collection().insert_one(data)
        # ObjectId to String convert
        comment.id = str(result.inserted_id)
        return comment

    def find(self, query: dict) -> List[CommentModel]:
        cursor = self.collection().find(query)
        return [self._map_document_to_model(doc) for doc in cursor]

    def get(self, comment_id: str) -> Optional[CommentModel]:
        try:
            doc = self.collection().find_one({"_id": ObjectId(comment_id)})
            return self._map_document_to_model(doc) if doc else None
        except:
            return None

    def update(self, comment: CommentModel) -> CommentModel:
        self.collection().update_one(
            {"_id": ObjectId(comment.id)},
            {"$set": {"content": comment.content, "updated_at": comment.updated_at}}
        )
        return comment

    def delete(self, comment_id: str):
        self.collection().delete_one({"_id": ObjectId(comment_id)})

    # Helper function
    def _map_document_to_model(self, doc) -> CommentModel:
        doc["id"] = str(doc["_id"]) 
        return CommentModel.from_bson(doc)