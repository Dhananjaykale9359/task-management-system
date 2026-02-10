import { useState, useEffect } from "react";
import StatusBadge from "./StatusBadge";
import { updateProgress, addComment, getComments } from "../api/taskApi";

// ADDED 'mode' TO THE PROPS BELOW
function TaskCard({ task, isAdmin = false, onEdit, onDelete, mode }) {
  const [comment, setComment] = useState("");
  const [comments, setComments] = useState([]);

  /* =========================
      LOAD COMMENTS
  ========================= */
  useEffect(() => {
    getComments(task.id)
      .then((res) => setComments(res.data))
      .catch((err) => console.error("Failed to load comments", err));
  }, [task.id]);

  /* =========================
      UPDATE PROGRESS
  ========================= */
  const handleProgress = async (value) => {
    try {
      await updateProgress(task.id, value);
      window.location.reload(); 
    } catch (error) {
      console.error("Failed to update progress", error);
    }
  };

  /* =========================
      ADD COMMENT
  ========================= */
  const submitComment = async () => {
    if (!comment.trim()) return;

    try {
      await addComment(task.id, comment);
      setComment("");

      // reload comments after adding
      const res = await getComments(task.id);
      setComments(res.data);
    } catch (error) {
      console.error("Failed to add comment", error);
    }
  };

  return (
    <div className="task-card">
      <div className="task-header">
        <h3>{task.title}</h3>
        <span className={`status-badge ${task.status.replace(" ", "-").toLowerCase()}`}>
          {task.status}
        </span>
      </div>

      <p className="task-desc">{task.description}</p>

      <div className="task-meta">
        <span>📅 Due: {task.due_date}</span>
      </div>

      {/* Progress */}
      <div className="progress-wrapper">
        <div className="progress-label">
          Progress: <strong>{task.progress}%</strong>
        </div>
        <input
          type="range"
          min="0"
          max="100"
          value={task.progress}
          onChange={(e) => handleProgress(e.target.value)}
        />
      </div>

      {/* Add Comment */}
      <div className="comment-box">
        <input
          type="text"
          placeholder="Add a comment for Task"
          value={comment}
          onChange={(e) => setComment(e.target.value)}
        />
        <button onClick={submitComment}>Add</button>
      </div>

      {/* Existing Comments */}
      <div className="comments-section">
        <strong>Comments</strong>
        {comments.length === 0 ? (
          <p className="muted">No comments yet</p>
        ) : (
          comments.map((c) => (
            <p key={c.id} className="comment-item">• {c.comment}</p>
          ))
        )}
      </div>

      {/* Admin Controls */}
      {isAdmin && onDelete && (
        <div className="admin-actions">
          <button
            className="delete-btn"
            onClick={() => onDelete(task.id)}
          >
            Delete Task
          </button>
        </div>
      )}

      {/* Update Button - Now works because 'mode' is defined in props */}
        {isAdmin && onEdit && (
          <div className="admin-actions">
            <button
              className="update-btn"
              onClick={() => onEdit(task)}
            >
              Update Task
            </button>
          </div>
        )}

    </div>
  );
}

export default TaskCard;