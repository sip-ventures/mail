import { useState } from "react";
import { NavLink } from "react-router-dom";
import { Menu } from "lucide-react";
import { Sheet, SheetContent, SheetTitle, SheetTrigger } from "@/components/ui/sheet";
import { MOBILE_MORE } from "@/features/shell/navItems";
import { SignOutButton } from "@/features/shell/SignOutButton";
import { useWorkspace } from "@/features/workspace/WorkspaceProvider";

export function MoreSheet({ triggerClass }: { triggerClass: string }) {
  const [open, setOpen] = useState(false);
  const workspace = useWorkspace();

  return (
    <Sheet open={open} onOpenChange={setOpen}>
      <SheetTrigger data-testid="mobile-more-trigger" className={triggerClass}>
        <Menu className="h-5 w-5" strokeWidth={1.5} />
        More
      </SheetTrigger>
      <SheetContent side="bottom" data-testid="mobile-more-sheet" className="rounded-t-2xl bg-background px-5 pb-10">
        <SheetTitle className="font-serif text-xl font-normal">More</SheetTitle>
        <p className="text-xs text-muted-foreground truncate">{workspace.email}</p>
        <div className="mt-5 grid grid-cols-2 gap-3">
          {MOBILE_MORE.map(({ id, label, path, icon: Icon }) => (
            <NavLink
              key={id}
              to={path}
              onClick={() => setOpen(false)}
              data-testid={`mobile-more-${id}`}
              className={({ isActive }) =>
                `flex items-center gap-3 rounded-xl border px-4 py-4 text-sm transition-colors ${
                  isActive ? "border-primary/40 bg-primary/5 text-primary" : "border-border bg-card"
                }`
              }
            >
              <Icon className="h-4 w-4" strokeWidth={1.5} />
              {label}
            </NavLink>
          ))}
        </div>
        <div className="mt-6 border-t border-border pt-4">
          <SignOutButton testId="mobile-signout-button" />
        </div>
      </SheetContent>
    </Sheet>
  );
}
