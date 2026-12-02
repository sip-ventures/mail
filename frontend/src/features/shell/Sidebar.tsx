import { NavLink } from "react-router-dom";
import { useWorkspace } from "@/features/workspace/WorkspaceProvider";
import { NAV_ITEMS } from "@/features/shell/navItems";
import { SignOutButton } from "@/features/shell/SignOutButton";

export function Sidebar() {
  const workspace = useWorkspace();
  return (
    <aside className="hidden md:flex fixed inset-y-0 left-0 w-64 flex-col border-r border-border bg-background px-5 py-8">
      <p className="font-serif text-2xl px-3">Studio Mail</p>
      <div className="mt-8 rounded-xl border border-border bg-card px-4 py-3" data-testid="sidebar-workspace-card">
        <p className="eyebrow">Workspace · {workspace.role}</p>
        <p data-testid="workspace-name-display" className="mt-1 font-serif text-lg leading-snug truncate">{workspace.name}</p>
      </div>
      <nav className="mt-8 flex flex-col gap-1">
        {NAV_ITEMS.map(({ id, label, path, icon: Icon }) => (
          <NavLink
            key={id}
            to={path}
            end={path === "/"}
            data-testid={`desktop-nav-${id}`}
            className={({ isActive }) =>
              `flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm transition-colors ${
                isActive ? "bg-primary/10 text-primary" : "text-foreground/70 hover:bg-secondary hover:text-foreground"
              }`
            }
          >
            <Icon className="h-4 w-4" strokeWidth={1.5} />
            {label}
          </NavLink>
        ))}
      </nav>
      <div className="mt-auto border-t border-border pt-5">
        <p data-testid="sidebar-user-email" className="px-3 pb-2 text-xs text-muted-foreground truncate">{workspace.email}</p>
        <SignOutButton testId="desktop-signout-button" />
      </div>
    </aside>
  );
}
