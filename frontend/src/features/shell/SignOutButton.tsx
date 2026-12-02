import { LogOut } from "lucide-react";
import { useQueryClient } from "@tanstack/react-query";
import { supabase } from "@/lib/supabase";

export function SignOutButton({ testId }: { testId: string }) {
  const queryClient = useQueryClient();

  async function signOut() {
    await supabase.auth.signOut();
    queryClient.clear();
  }

  return (
    <button
      type="button"
      onClick={signOut}
      data-testid={testId}
      className="flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm text-muted-foreground hover:text-primary hover:bg-secondary transition-colors"
    >
      <LogOut className="h-4 w-4" strokeWidth={1.5} />
      Sign out
    </button>
  );
}
