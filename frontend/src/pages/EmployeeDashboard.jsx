import Navbar from "../components/Navbar";
import { useEffect, useState } from "react";
import { getMyTasks } from "../api/taskApi";
import TaskCard from "../components/TaskCard";
import "../styles/dashboard.css";

function EmployeeDashboard() {

  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);

  // ✅ Pagination States
  const [page, setPage] = useState(1);
  const limit = 5;

  useEffect(() => {
    loadTasks();
  }, []);

  const loadTasks = async () => {
    try {
      const res = await getMyTasks();
      setTasks(Array.isArray(res.data) ? res.data : []);
    } catch (error) {
      console.error("Failed to load employee tasks", error);
      setTasks([]);
    } finally {
      setLoading(false);
    }
  };

  /* =====================
     PAGINATION LOGIC
  ===================== */

  const startIndex = (page - 1) * limit;
  const paginatedTasks = tasks.slice(startIndex, startIndex + limit);

  const hasMore = startIndex + limit < tasks.length;

  const PaginationUI = () => (
    <div className="pagination" style={{ marginTop: "20px", textAlign: "center" }}>

      <button
        disabled={page === 1}
        onClick={() => setPage(page - 1)}
      >
        ◀ Previous
      </button>

      <span style={{ margin: "0 15px", fontWeight: "bold" }}>
        Page {page}
      </span>

      <button
        disabled={!hasMore}
        onClick={() => setPage(page + 1)}
      >
        Next ▶
      </button>

    </div>
  );

  return (
    <>
      {/* ✅ Navbar still controls logout button */}
      <Navbar />

      <div className="dashboard-container">
        <h2>Employee Dashboard</h2>

        {/* LOADING STATE */}
        {loading && <p>Loading tasks...</p>}

        {/* EMPTY STATE */}
        {!loading && tasks.length === 0 && (
          <div className="empty-state">
            <p>No tasks assigned yet</p>
            <small>Please check back later</small>
          </div>
        )}

        {/* TASK LIST */}
        {!loading && paginatedTasks.map((task) => (
          <TaskCard key={task.id} task={task} />
        ))}

        {/* ✅ Pagination Bottom */}
        {!loading && tasks.length > limit && (
          <PaginationUI />
        )}

      </div>
    </>
  );
}

export default EmployeeDashboard;
