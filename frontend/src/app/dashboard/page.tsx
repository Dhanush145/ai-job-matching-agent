
import { Suspense } from "react";
import { connection } from "next/server";
import { cookies } from "next/headers";
import { redirect } from "next/navigation";
import DashboardClient from "./DashboardClient";

async function AuthenticatedDashboard() {
  await connection();

  const cookieStore = await cookies();
  const token = cookieStore.get("jobpilot_token")?.value;

  if (!token) {
    redirect("/login");
  }

  const backendUrl =
    process.env.BACKEND_URL || "http://127.0.0.1:8000";

  const response = await fetch(`${backendUrl}/api/auth/me`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
    cache: "no-store",
  });

  if (!response.ok) {
    redirect("/login");
  }

  const user = await response.json();

  return <DashboardClient user={user} />;
}

export default function DashboardPage() {
  return (
    <Suspense fallback={<div>Loading dashboard...</div>}>
      <AuthenticatedDashboard />
    </Suspense>
  );
}
