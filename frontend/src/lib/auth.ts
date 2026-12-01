
export interface AuthUser {
  id: number;
  name: string;
  email: string;
  is_active: boolean;
}

export async function registerUser(data: {
  name: string;
  email: string;
  password: string;
}) {
  const response = await fetch("/api/auth/register", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });

  const result = await response.json();

  if (!response.ok) {
    throw new Error(result.detail || "Registration failed");
  }

  return result as AuthUser;
}

export async function loginUser(data: {
  email: string;
  password: string;
}) {
  const response = await fetch("/api/auth/login", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });

  const result = await response.json();

  if (!response.ok) {
    throw new Error(result.detail || "Login failed");
  }

  return result as { user: AuthUser; message: string };
}

export async function getCurrentUser(): Promise<AuthUser | null> {
  const response = await fetch("/api/auth/me", {
    cache: "no-store",
  });

  if (!response.ok) return null;

  return response.json();
}

export async function logoutUser() {
  await fetch("/api/auth/logout", {
    method: "POST",
  });
}
