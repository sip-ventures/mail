import { supabase } from "@/lib/supabase";
import { clearSavedPrompts } from "@/features/home/usePromptDraft";

// Leaves nothing from this account behind for the next person on the same browser.
export async function signOut(): Promise<void> {
  clearSavedPrompts();
  await supabase.auth.signOut();
}
