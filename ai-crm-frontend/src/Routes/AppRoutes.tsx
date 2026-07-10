import { Routes, Route, Navigate } from "react-router-dom";

import DashboardLayout from "../layouts/DashBoardLayout";
import LogInteraction from "../pages/LoginInteration";

const AppRoutes = () => {
  return (
    <Routes>
      <Route element={<DashboardLayout />}>
        <Route
          path="/"
          element={<Navigate to="/log-interaction" replace />}
        />

        <Route
          path="/log-interaction"
          element={<LogInteraction />}
        />
      </Route>
    </Routes>
  );
};

export default AppRoutes;