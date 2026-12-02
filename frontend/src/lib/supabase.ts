import { createClient, SupabaseClient } from "@supabase/supabase-js";

type PublicConfig = { supabase_url: string; supabase_anon_key: string };

// Read before the client consumes the hash: only a real recovery link may set a new password.
export const recoveryLinkOpened = new URLSearchParams(window.location.hash.slice(1)).get("type") === "recovery";

export let supabase: SupabaseClient;

// The public anon key comes from the backend, so no Supabase key is baked into the browser bundle.
export async function initSupabase(): Promise<void> {
  const response = await fetch(`${process.env.REACT_APP_BACKEND_URL}/api/config`);
  if (!response.ok) throw new Error("Could not load app configuration");
  const config = (await response.json()) as PublicConfig;
  supabase = createClient(config.supabase_url, config.supabase_anon_key, {
    auth: { flowType: "implicit", persistSession: true, autoRefreshToken: true, detectSessionInUrl: true },
  });
}

export const authRedirect = (path: string): string => `${window.location.origin}${path}`;
