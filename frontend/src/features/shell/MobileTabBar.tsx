import { NavLink } from "react-router-dom";
import { MOBILE_PRIMARY } from "@/features/shell/navItems";
import { MoreSheet } from "@/features/shell/MoreSheet";

const tabClass = (isActive: boolean) =>
  `flex flex-1 flex-col items-center gap-1 py-2.5 text-[11px] transition-colors ${isActive ? "text-primary" : "text-muted-foreground"}`;

export function MobileTabBar() {
  return (
    <nav
      data-testid="mobile-tab-bar"
      className="md:hidden fixed bottom-0 inset-x-0 z-40 flex border-t border-border bg-background/90 backdrop-blur-lg pb-[env(safe-area-inset-bottom)]"
    >
      {MOBILE_PRIMARY.map(({ id, label, path, icon: Icon }) => (
        <NavLink key={id} to={path} end={path === "/"} data-testid={`mobile-tab-${id}`} className={({ isActive }) => tabClass(isActive)}>
          <Icon className="h-5 w-5" strokeWidth={1.5} />
          {label}
        </NavLink>
      ))}
      <MoreSheet triggerClass={tabClass(false)} />
    </nav>
  );
}
