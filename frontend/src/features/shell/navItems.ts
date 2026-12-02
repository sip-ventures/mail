import { BarChart3, BookOpen, Compass, LayoutTemplate, LucideIcon, Palette, Send, Settings, Users } from "lucide-react";

export type NavItem = { id: string; label: string; path: string; icon: LucideIcon };

export const NAV_ITEMS: NavItem[] = [
  { id: "home", label: "Home", path: "/", icon: Compass },
  { id: "campaigns", label: "Campaigns", path: "/campaigns", icon: Send },
  { id: "templates", label: "Templates", path: "/templates", icon: LayoutTemplate },
  { id: "contacts", label: "Contacts", path: "/contacts", icon: Users },
  { id: "recipes", label: "Recipes", path: "/recipes", icon: BookOpen },
  { id: "reports", label: "Reports", path: "/reports", icon: BarChart3 },
  { id: "brand", label: "Brand", path: "/brand", icon: Palette },
  { id: "settings", label: "Settings", path: "/settings", icon: Settings },
];

export const MOBILE_PRIMARY = NAV_ITEMS.slice(0, 4);
export const MOBILE_MORE = NAV_ITEMS.slice(4);
