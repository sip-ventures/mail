import { BarChart3, BookOpen, LayoutTemplate, LucideIcon, Palette, Send, Settings, Users } from "lucide-react";

export type EmptyScreenKey = "campaigns" | "templates" | "contacts" | "recipes" | "reports" | "brand" | "settings";

type EmptyScreen = { title: string; tag: string; heading: string; body: string; icon: LucideIcon };

export const EMPTY_SCREENS: Record<EmptyScreenKey, EmptyScreen> = {
  campaigns: {
    title: "Campaigns", tag: "No. 01 · Campaigns", icon: Send,
    heading: "No campaigns yet",
    body: "Every email you draft, approve and send will be kept here, with who received it and when.",
  },
  templates: {
    title: "Templates", tag: "No. 02 · Templates", icon: LayoutTemplate,
    heading: "No saved templates yet",
    body: "Layouts you keep for exhibitions, new work and studio news will be collected here so each email starts from your own design.",
  },
  contacts: {
    title: "Contacts", tag: "No. 03 · Contacts", icon: Users,
    heading: "Your contact list is empty",
    body: "Collectors, galleries, press and friends of the studio will live here, along with the permission they gave you to email them.",
  },
  recipes: {
    title: "Recipes", tag: "No. 04 · Recipes", icon: BookOpen,
    heading: "No recipes yet",
    body: "Recipes will let you save an email you send again and again, like a monthly studio note, so it is one tap the next time.",
  },
  reports: {
    title: "Reports", tag: "No. 05 · Reports", icon: BarChart3,
    heading: "Nothing to report yet",
    body: "After your first send, you'll see how many people opened your email and clicked through to your work.",
  },
  brand: {
    title: "Brand", tag: "No. 06 · Brand", icon: Palette,
    heading: "Your brand isn't set up yet",
    body: "Your logo, colours, fonts and the way you like to write will be gathered here and used in every draft.",
  },
  settings: {
    title: "Settings", tag: "No. 07 · Settings", icon: Settings,
    heading: "No settings to change yet",
    body: "Your account, sender details and workspace members will be managed here.",
  },
};
