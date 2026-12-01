
import { NextRequest } from "next/server";
import { cookies } from "next/headers";

type RouteContext = {
  params: Promise<{ path: string[] }>;
};

async function proxyRequest(
  request: NextRequest,
  context: RouteContext
) {
  const cookieStore = await cookies();
  const token = cookieStore.get("jobpilot_token")?.value;

  if (!token) {
    return Response.json(
      { detail: "Not authenticated. Please log in." },
      { status: 401 }
    );
  }

  const { path } = await context.params;

  const backendUrl =
    process.env.BACKEND_URL || "http://127.0.0.1:8000";

  const endpoint = path.map(encodeURIComponent).join("/");
  const url = `${backendUrl}/${endpoint}${request.nextUrl.search}`;

  // Forward the original headers, preserving multipart boundary.
  const headers = new Headers(request.headers);

  headers.set("Authorization", `Bearer ${token}`);
  headers.delete("host");
  headers.delete("cookie");
  headers.delete("content-length");

  // IMPORTANT: Preserve the original request body.
  const hasBody = !["GET", "HEAD"].includes(request.method);

  const body = hasBody
    ? await request.arrayBuffer()
    : undefined;

  const backendResponse = await fetch(url, {
    method: request.method,
    headers,
    body,
    cache: "no-store",
    redirect: "manual",
  });

  const responseHeaders = new Headers(backendResponse.headers);

  responseHeaders.delete("content-encoding");
  responseHeaders.delete("content-length");
  responseHeaders.delete("transfer-encoding");
  responseHeaders.delete("connection");

  return new Response(backendResponse.body, {
    status: backendResponse.status,
    headers: responseHeaders,
  });
}

export const GET = proxyRequest;
export const POST = proxyRequest;
export const PUT = proxyRequest;
export const PATCH = proxyRequest;
export const DELETE = proxyRequest;
