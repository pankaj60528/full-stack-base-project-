import * as React from 'react';
import { useState, useEffect } from 'react';
import CommentService from 'frontend/services/comment.service';

const Dashboard: React.FC = () => {
  const [comments, setComments] = useState<any[]>([]);
  const [newComment, setNewComment] = useState('');
  const [loading, setLoading] = useState(false);
  
  // Edit State: Kaunsa comment edit ho raha hai
  const [editingId, setEditingId] = useState<string | null>(null);
  const [editContent, setEditContent] = useState('');

  const taskId = 'task_123';
  const commentService = new CommentService();

  useEffect(() => {
    loadComments();
  }, []);

  const loadComments = () => {
    commentService.getComments(taskId)
      .then((res) => setComments(res.data))
      .catch((err) => console.error(err));
  };

  const handleAddComment = () => {
    if (!newComment.trim()) return;
    setLoading(true);
    commentService.createComment(taskId, newComment)
      .then(() => {
        setNewComment('');
        loadComments();
      })
      .catch(() => alert('Error adding comment'))
      .finally(() => setLoading(false));
  };

  const handleDelete = (commentId: string) => {
    if (!window.confirm('Delete this comment?')) return;
    commentService.deleteComment(commentId)
      .then(() => loadComments())
      .catch(() => alert('Error deleting comment'));
  };

  // Edit Shuru Karne ka Function
  const startEditing = (comment: any) => {
    setEditingId(comment.id || comment._id);
    setEditContent(comment.content);
  };

  // Edit Save Karne ka Function
  const handleUpdate = () => {
    if (!editingId || !editContent.trim()) return;

    commentService.updateComment(editingId, editContent)
      .then(() => {
        setEditingId(null); // Edit mode band
        loadComments();     // List refresh
      })
      .catch(() => alert('Error updating comment'));
  };

  return (
    <div className="p-10 font-sans max-w-2xl mx-auto">
      <h1 className="text-3xl font-bold mb-6 text-gray-800">Task Comments</h1>

      <div className="flex gap-2 mb-8">
        <input
          type="text"
          value={newComment}
          onChange={(e) => setNewComment(e.target.value)}
          placeholder="Write a comment..."
          className="border p-3 flex-1 rounded shadow-sm focus:outline-none focus:ring-2 ring-blue-500"
        />
        <button
          onClick={handleAddComment}
          disabled={loading}
          className="bg-blue-600 text-white px-6 py-3 rounded font-bold hover:bg-blue-700 disabled:opacity-50"
        >
          {loading ? 'Adding...' : 'Add'}
        </button>
      </div>

      <div className="space-y-4">
        {comments.map((comment: any) => (
          <div key={comment.id || comment._id} className="border p-4 rounded bg-white shadow-sm flex justify-between items-center">
            
            {/* Agar Edit Mode On hai toh Input dikhao, nahi toh Text */}
            {editingId === (comment.id || comment._id) ? (
              <div className="flex gap-2 flex-1 mr-4">
                <input 
                  type="text" 
                  value={editContent} 
                  onChange={(e) => setEditContent(e.target.value)}
                  className="border p-1 flex-1 rounded"
                />
                <button onClick={handleUpdate} className="text-green-600 font-bold">Save</button>
                <button onClick={() => setEditingId(null)} className="text-gray-500">Cancel</button>
              </div>
            ) : (
              <div>
                <p className="text-gray-800">{comment.content}</p>
                <span className="text-xs text-gray-400">User: {comment.account_id}</span>
              </div>
            )}

            {/* Buttons (Sirf tab dikhao jab edit na chal raha ho) */}
            {editingId !== (comment.id || comment._id) && (
              <div className="flex gap-3">
                <button 
                  onClick={() => startEditing(comment)} 
                  className="text-blue-500 text-sm hover:underline"
                >
                  Edit
                </button>
                <button 
                  onClick={() => handleDelete(comment.id || comment._id)} 
                  className="text-red-500 text-sm hover:underline"
                >
                  Delete
                </button>
              </div>
            )}

          </div>
        ))}
      </div>
    </div>
  );
};

export default Dashboard;