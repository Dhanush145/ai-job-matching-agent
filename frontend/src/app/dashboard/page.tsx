import { Suspense } from "react";
import { cookies } from "next/headers";
import { redirect } from "next/navigation";
import DashboardClient from "./DashboardClient";
import type { AuthUser } from "@/lib/auth";

const BACKEND_URL =
  process.env.BACKEND_URL || "http://127.0.0.1:8000";

async function AuthenticatedDashboard() {
  const cookieStore = await cookies();
  const token = cookieStore.get("jobpilot_token")?.value;

  if (!token) {
    redirect("/login");
  }

  const response = await fetch(`${BACKEND_URL}/api/auth/me`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
    cache: "no-store",
  }).catch(() => null);

  if (!response || !response.ok) {
    redirect("/login");
  }

  const user: AuthUser = await response.json();

  return <DashboardClient user={user} />;
}

export default function DashboardPage() {
  return (
    <Suspense
      fallback={
        <div className="flex min-h-screen items-center justify-center">
          Loading your JobPilot workspace...
        </div>
      }
    >
      <AuthenticatedDashboard />
    </Suspense>
  );
}