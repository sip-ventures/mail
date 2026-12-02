import { createClient } from "@supabase/supabase-js";

// Browser client uses only the public anon key; RLS protects every row.
export const supabase = createClient(
  process.env.REACT_APP_SUPABASE_URL as string,
  process.env.REACT_APP_SUPABASE_ANON_KEY as string,
  { auth: { flowType: "implicit", persistSession: true, autoRefreshToken: true, detectSessionInUrl: true } },
);

export const authRedirect = (path: string): string => `${window.location.origin}${path}`;
