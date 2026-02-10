import { Navigate } from "react-router-dom";
import { getToken } from "../utils/token";

/**
 * ProtectedRoute
 * - Blocks unauthenticated users
 * - Optionally restricts by role
 */
function ProtectedRoute({ children, role }) {
  const token = getToken();

  // Not logged in
  if (!token) {
    return <Navigate to="/" replace />;
  }

  // Decode token payload
  const payload = JSON.parse(atob(token.split(".")[1]));

  // Role check (if role is specified)
  if (role && payload.role !== role) {
    return <Navigate to="/" replace />;
  }

  return children;
}

export default ProtectedRoute;
