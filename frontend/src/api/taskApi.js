import api from "./axios";

/**
 * Get all tasks (Admin)
 */
// export const getAllTasks = async () => {
//   const response = await api.get("/tasks");
//   return response.data;
// };

//After adding Pagination 
export const getAllTasks = (page = 1, limit = 5) =>
  api.get(`/tasks?page=${page}&limit=${limit}`);


/**
 * Get assigned tasks (Employee)
 */
// export const getMyTasks = async () => {
//   const res = await api.get("/tasks/my");
//   return res.data;
// };

export const getMyTasks = () => api.get("/tasks/me");




export const createTask = async (taskData) => {
  const response = await api.post("/tasks", taskData);
  return response.data;
};


export const updateProgress = async (taskId, progress) => {
  await api.patch(`/tasks/${taskId}/progress`, { progress });
};

export const addComment = async (taskId, comment) => {
  await api.post(`/tasks/${taskId}/comments`, { comment });
};

// export const updateTask = async (taskId, data) => {
//   const res = await api.put(`/tasks/${taskId}`, data);
//   return res.data;
// };

export const updateTask = (id, data) =>
  api.put(`/tasks/${id}/admin`, data);



export const deleteTask = async (taskId) => {
  await api.delete(`/tasks/${taskId}`);
};

export const getComments = (taskId) =>
  api.get(`/tasks/${taskId}/comments`);


