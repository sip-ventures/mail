import { createContext, ReactNode, useContext } from "react";
import { useQuery } from "@tanstack/react-query";
import { Button } from "@/components/ui/button";
import { FullPageLoader } from "@/components/FullPageLoader";
import { apiGet } from "@/lib/api";
import { supabase } from "@/lib/supabase";
import { useAuth } from "@/features/auth/AuthProvider";

export type Workspace = { id: string; name: string; role: string; email: string; full_name: string | null };

const WorkspaceContext = createContext<Workspace | null>(null);

export function WorkspaceProvider({ children }: { children: ReactNode }) {
  const userId = useAuth().session?.user.id;
  const query = useQuery({ queryKey: ["workspace", userId], queryFn: () => apiGet<Workspace>("/workspace") });

  if (query.isPending) return <FullPageLoader />;
  if (query.isError) {
    return (
      <div data-testid="workspace-error" className="min-h-screen flex flex-col items-center justify-center gap-6 px-6 text-center">
        <h1 className="font-serif text-3xl">We couldn't open your workspace</h1>
        <p className="text-muted-foreground max-w-sm">{query.error.message}</p>
        <div className="flex gap-3">
          <Button onClick={() => query.refetch()} data-testid="workspace-retry-button" className="rounded-full">Try again</Button>
          <Button variant="outline" onClick={() => supabase.auth.signOut()} data-testid="workspace-signout-button" className="rounded-full">Sign out</Button>
        </div>
      </div>
    );
  }
  return <WorkspaceContext.Provider value={query.data}>{children}</WorkspaceContext.Provider>;
}

export function useWorkspace(): Workspace {
  const workspace = useContext(WorkspaceContext);
  if (!workspace) throw new Error("useWorkspace must be used inside WorkspaceProvider");
  return workspace;
}
