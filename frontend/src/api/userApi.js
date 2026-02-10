import api from "./axios";

export const getEmployees = () => {
  return api.get("/users/employees");
};
