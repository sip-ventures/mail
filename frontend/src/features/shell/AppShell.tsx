import { Outlet } from "react-router-dom";
import { useWorkspace } from "@/features/workspace/WorkspaceProvider";
import { Sidebar } from "@/features/shell/Sidebar";
import { MobileTabBar } from "@/features/shell/MobileTabBar";

export function AppShell() {
  const workspace = useWorkspace();
  return (
    <div className="min-h-screen bg-background">
      <Sidebar />
      <header className="md:hidden sticky top-0 z-30 flex items-center justify-between border-b border-border bg-background/90 backdrop-blur-lg px-5 py-4">
        <p className="font-serif text-lg">Studio Mail</p>
        <p data-testid="mobile-workspace-name" className="eyebrow truncate max-w-[55%]">{workspace.name}</p>
      </header>
      <main className="md:pl-64 pb-28 md:pb-0">
        <div className="mx-auto max-w-4xl px-5 py-10 sm:px-10 md:py-16">
          <Outlet />
        </div>
      </main>
      <MobileTabBar />
    </div>
  );
}
