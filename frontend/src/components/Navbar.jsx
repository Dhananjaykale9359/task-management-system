import { useContext } from "react";
import { AuthContext } from "../auth/AuthContext";
import { useNavigate } from "react-router-dom";

function Navbar({ role, onActionChange }) {
  const { logout } = useContext(AuthContext);
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/");
  };

return (
  <div className="navbar">
    {/* LEFT: ACTIONS */}
    {role === "admin" && (
      <div className="nav-actions">
        <button onClick={() => onActionChange("view")}>View Tasks</button>
        <button onClick={() => onActionChange("create")}>Create</button>
        <button onClick={() => onActionChange("update")}>Update</button>
        <button onClick={() => onActionChange("delete")}>Delete</button>
      </div>
    )}

    {/* RIGHT: LOGOUT */}
    <button className="logout-btn" onClick={handleLogout}>
      Logout
    </button>
  </div>
);
}

export default Navbar;
