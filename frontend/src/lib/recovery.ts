import type { Session } from "@supabase/supabase-js";

type AmrEntry = { method: string };

// Supabase marks sessions created from a password-reset link with amr method "recovery".
export function isRecoverySession(session: Session | null): boolean {
  if (!session) return false;
  const payload = session.access_token.split(".")[1];
  const claims = JSON.parse(atob(payload.replace(/-/g, "+").replace(/_/g, "/"))) as { amr?: AmrEntry[] };
  return (claims.amr ?? []).some((entry) => entry.method === "recovery");
}
