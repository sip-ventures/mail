import { supabase } from "@/lib/supabase";

const API = `${process.env.REACT_APP_BACKEND_URL}/api`;

type RequestOptions = { method?: "GET" | "PUT" | "POST" | "DELETE"; json?: unknown; form?: FormData };

const FRIENDLY: Record<number, string> = {
  401: "Your login has expired. Please sign in again.",
  403: "You don't have access to this.",
  404: "We couldn't find that.",
  413: "That file is too large.",
};

function friendly(status: number, detail: unknown): string {
  if ((status === 422 || status === 413 || status === 403 || status === 404) && typeof detail === "string") return detail;
  if (status === 422) return "Some details need fixing. Please check the form.";
  return FRIENDLY[status] ?? "Something went wrong on our side. Please try again in a moment.";
}

export async function apiRequest<T>(path: string, { method = "GET", json, form }: RequestOptions = {}): Promise<T> {
  const { data } = await supabase.auth.getSession();
  const token = data.session?.access_token;
  const headers: Record<string, string> = token ? { Authorization: `Bearer ${token}` } : {};
  if (json !== undefined) headers["Content-Type"] = "application/json";
  let response: Response;
  try {
    response = await fetch(`${API}${path}`, { method, headers, body: form ?? (json !== undefined ? JSON.stringify(json) : undefined) });
  } catch {
    throw new Error("We can't reach Studio Mail right now. Check your connection and try again.");
  }
  if (response.status === 401) await supabase.auth.signOut(); // route guards send the user back to sign-in
  if (!response.ok) {
    const body = await response.json().catch(() => ({}));
    throw new Error(friendly(response.status, body.detail));
  }
  return response.json() as Promise<T>;
}

export const apiGet = <T,>(path: string): Promise<T> => apiRequest<T>(path);
