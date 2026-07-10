import { Outlet } from "react-router-dom";

function DashBoardLayout() {
  return (
    <div style={{ minHeight: "100vh", background: "#f8fafc", padding: "24px" }}>
      <header style={{ marginBottom: "24px" }}>
        <h1 style={{ margin: 0, fontSize: "1.5rem" }}>AI CRM</h1>
      </header>
      <main>
        <Outlet />
      </main>
    </div>
  );
}

export default DashBoardLayout;