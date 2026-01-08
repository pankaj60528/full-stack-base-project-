import axios from 'axios';
import APIService from 'frontend/services/api.service';

export default class CommentService extends APIService {
  private backendUrl = 'http://localhost:8080/api';

  getComments(taskId: string) {
    return axios.get(`${this.backendUrl}/tasks/${taskId}/comments`);
  }

  createComment(taskId: string, content: string) {
    return axios.post(`${this.backendUrl}/tasks/${taskId}/comments`, {
      account_id: 'user_1',
      task_id: taskId,
      content: content,
    });
  }

  // YE NAYA FUNCTION HAI EDIT KE LIYE
  updateComment(commentId: string, content: string) {
    return axios.patch(`${this.backendUrl}/comments/${commentId}`, {
      account_id: 'user_1',
      content: content,
    });
  }

  deleteComment(commentId: string) {
    return axios.delete(`${this.backendUrl}/comments/${commentId}`, {
      data: { account_id: 'user_1' },
    });
  }
}
