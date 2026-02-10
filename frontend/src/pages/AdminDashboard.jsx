import { useEffect, useState } from "react";
import {
  getAllTasks,
  createTask,
  deleteTask,
  updateTask,
} from "../api/taskApi";
import { getEmployees } from "../api/userApi";
import TaskCard from "../components/TaskCard";
import Navbar from "../components/Navbar";
import "../styles/dashboard.css";

function AdminDashboard() {

  const today = new Date().toISOString().split("T")[0];

  const [mode, setMode] = useState("view");
  const [tasks, setTasks] = useState([]);
  const [selectedTask, setSelectedTask] = useState(null);
  const [search, setSearch] = useState("");
  const [status, setStatus] = useState("");

  const [page, setPage] = useState(1);
  const limit = 5;
  const [hasMore, setHasMore] = useState(true);

  const [employees, setEmployees] = useState([]);
  const [searchUser, setSearchUser] = useState("");
  const [showDropdown, setShowDropdown] = useState(false);

  const [form, setForm] = useState({
    title: "",
    description: "",
    user_id: "",
    due_date: "",
  });

  const loadTasks = async (pageNumber = page) => {
    try {
      const res = await getAllTasks(pageNumber, limit);
      setTasks(res.data);
      setHasMore(res.data.length === limit);
    } catch (error) {
      console.error("Failed to load tasks", error);
    }
  };

  const loadEmployees = async () => {
    try {
      const res = await getEmployees();
      setEmployees(res.data);
    } catch (error) {
      console.error("Failed to load employees", error);
    }
  };

  useEffect(() => {
    loadTasks(page);
    loadEmployees();
  }, [page]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await createTask(form);
      resetForm();
      loadTasks();
      setMode("view");
    } catch (error) {
      console.error("Create task failed", error);
    }
  };

  const handleUpdate = async (e) => {
    e.preventDefault();
    try {
      await updateTask(selectedTask.id, form);
      resetForm();
      setMode("view");
      loadTasks();
    } catch (error) {
      console.error("Update task failed", error);
    }
  };

  const handleDelete = async (id) => {
    try {
      await deleteTask(id);
      loadTasks();
    } catch (error) {
      console.error("Delete failed", error);
    }
  };

  const resetForm = () => {
    setForm({ title: "", description: "", user_id: "", due_date: "" });
    setSelectedTask(null);
    setSearchUser("");
  };

  const filteredTasks = tasks
    .filter(
      (t) =>
        t.title.toLowerCase().includes(search.toLowerCase()) &&
        (status ? t.status === status : true)
    )
    .sort((a, b) => new Date(a.due_date) - new Date(b.due_date));

  const filteredEmployees = employees.filter((emp) =>
    `${emp.name} ${emp.email}`.toLowerCase().includes(searchUser.toLowerCase())
  );

  const PaginationUI = () => (
    <div className="pagination" style={{ margin: "20px 0", textAlign: "center" }}>
      <button disabled={page === 1} onClick={() => setPage(page - 1)}>
        ◀ Previous
      </button>

      <span style={{ margin: "0 15px", fontWeight: "bold" }}>
        Page {page}
      </span>

      <button disabled={!hasMore} onClick={() => setPage(page + 1)}>
        Next ▶
      </button>
    </div>
  );

  return (
    <>
      <Navbar role="admin" onActionChange={setMode} />

      <div className="dashboard-container">

        {mode === "view" && <h2>Admin Dashboard</h2>}

        {/* SEARCH BAR */}
        {mode === "view" && (
          <div className="filter-bar" style={{ marginBottom: "15px" }}>
            <input
              placeholder="Search by title"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
            />
            <select onChange={(e) => setStatus(e.target.value)}>
              <option value="">All Status</option>
              <option value="Pending">Pending</option>
              <option value="In Progress">In Progress</option>
              <option value="Completed">Completed</option>
            </select>
          </div>
        )}

        {/* VIEW MODE */}
        {mode === "view" && (
          <>
            {filteredTasks.map((task) => (
              <TaskCard key={task.id} task={task} isAdmin />
            ))}

            <PaginationUI />
          </>
        )}

        {/* CREATE MODE */}
        {mode === "create" && (
          <div className="card">
            <h3>Create Task</h3>
            <form className="task-form" onSubmit={handleSubmit}>
              <input
                placeholder="Title"
                value={form.title}
                onChange={(e) => setForm({ ...form, title: e.target.value })}
                required
              />

              <input
                placeholder="Description"
                value={form.description}
                onChange={(e) => setForm({ ...form, description: e.target.value })}
                required
              />

              <label>Assign Employee</label>

              <div style={{ position: "relative" }}>
                <input
                  placeholder="Search Employee..."
                  value={searchUser}
                  onChange={(e) => {
                    setSearchUser(e.target.value);
                    setShowDropdown(true);
                  }}
                  onFocus={() => setShowDropdown(true)}
                  required
                />

                {showDropdown && (
                  <div className="dropdown">
                    {filteredEmployees.map((emp) => (
                      <div
                        key={emp.id}
                        className="dropdown-item"
                        onClick={() => {
                          setForm({ ...form, user_id: emp.id });
                          setSearchUser(`${emp.name} (${emp.email})`);
                          setShowDropdown(false);
                        }}
                      >
                        {emp.name} ({emp.email})
                      </div>
                    ))}
                  </div>
                )}
              </div>

              <input
                type="date"
                value={form.due_date}
                min={today}
                onChange={(e) => setForm({ ...form, due_date: e.target.value })}
                required
              />

              <button type="submit">Create Task</button>
            </form>
          </div>
        )}

        {/* UPDATE SELECTION */}
        {mode === "update" && (
          <>
            <h3>Select Task To Update</h3>

            {tasks.map((task) => (
              <TaskCard
                key={task.id}
                task={task}
                isAdmin
                mode={mode}
                onEdit={(t) => {
                  setSelectedTask(t);
                  setForm({
                    title: t.title,
                    description: t.description,
                    user_id: t.user_id,
                    due_date: t.due_date,
                  });
                  setMode("updateForm");
                }}
              />
            ))}

            {/* Pagination Bottom */}
            <PaginationUI />
          </>
        )}

        {/* UPDATE FORM */}
        {mode === "updateForm" && selectedTask && (
          <div className="card">
            <h3>Update Task</h3>
            <form className="task-form" onSubmit={handleUpdate}>
              <input
                value={form.title}
                onChange={(e) => setForm({ ...form, title: e.target.value })}
              />

              <input
                value={form.description}
                onChange={(e) => setForm({ ...form, description: e.target.value })}
              />

              <label>Assign Employee</label>

              <div style={{ position: "relative" }}>
                <input
                  placeholder="Search Employee..."
                  value={searchUser}
                  onChange={(e) => {
                    setSearchUser(e.target.value);
                    setShowDropdown(true);
                  }}
                  onFocus={() => setShowDropdown(true)}
                  required
                />

                {showDropdown && (
                  <div className="dropdown">
                    {filteredEmployees.map((emp) => (
                      <div
                        key={emp.id}
                        className="dropdown-item"
                        onClick={() => {
                          setForm({ ...form, user_id: emp.id });
                          setSearchUser(`${emp.name} (${emp.email})`);
                          setShowDropdown(false);
                        }}
                      >
                        {emp.name} ({emp.email})
                      </div>
                    ))}
                  </div>
                )}
              </div>

              <input
                type="date"
                value={form.due_date}
                min={today}
                onChange={(e) => setForm({ ...form, due_date: e.target.value })}
                required
              />

              <div className="button-group">
                <button type="submit">Save Changes</button>
                <button type="button" onClick={() => setMode("view")}>
                  Cancel
                </button>
              </div>
            </form>
          </div>
        )}

        {/* DELETE MODE */}
        {mode === "delete" && (
          <>
            <h3>Select Task To Delete</h3>

            {tasks.map((task) => (
              <TaskCard
                key={task.id}
                task={task}
                isAdmin
                onDelete={handleDelete}
              />
            ))}

            {/* Pagination Bottom */}
            <PaginationUI />
          </>
        )}

      </div>
    </>
  );
}

export default AdminDashboard;
