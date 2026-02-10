function StatusBadge({ status }) {
  let color = "#999";

  if (status === "Pending") color = "#f57c00";
  if (status === "In Progress") color = "#1976d2";
  if (status === "Completed") color = "#388e3c";

  return (
    <span
      style={{
        padding: "4px 10px",
        borderRadius: "12px",
        background: color,
        color: "#fff",
        fontSize: "12px",
      }}
    >
      {status}
    </span>
  );
}

export default StatusBadge;
