// Types for the shadcn/ui components (shipped as .jsx) used by the app.
declare module "@/components/ui/button" {
  import type { ButtonHTMLAttributes, ForwardRefExoticComponent, RefAttributes } from "react";
  export type ButtonProps = ButtonHTMLAttributes<HTMLButtonElement> & {
    variant?: "default" | "destructive" | "outline" | "secondary" | "ghost" | "link";
    size?: "default" | "sm" | "lg" | "icon";
    asChild?: boolean;
  };
  export const Button: ForwardRefExoticComponent<ButtonProps & RefAttributes<HTMLButtonElement>>;
}

declare module "@/components/ui/input" {
  import type { ForwardRefExoticComponent, InputHTMLAttributes, RefAttributes } from "react";
  export const Input: ForwardRefExoticComponent<InputHTMLAttributes<HTMLInputElement> & RefAttributes<HTMLInputElement>>;
}

declare module "@/components/ui/label" {
  import type { ForwardRefExoticComponent, LabelHTMLAttributes, RefAttributes } from "react";
  export const Label: ForwardRefExoticComponent<LabelHTMLAttributes<HTMLLabelElement> & RefAttributes<HTMLLabelElement>>;
}

declare module "@/components/ui/sheet" {
  import type { ButtonHTMLAttributes, FC, HTMLAttributes, ReactNode } from "react";
  export const Sheet: FC<{ open?: boolean; onOpenChange?: (open: boolean) => void; children: ReactNode }>;
  export const SheetTrigger: FC<ButtonHTMLAttributes<HTMLButtonElement>>;
  export const SheetContent: FC<HTMLAttributes<HTMLDivElement> & { side?: "top" | "bottom" | "left" | "right" }>;
  export const SheetTitle: FC<HTMLAttributes<HTMLHeadingElement>>;
}

declare module "@/components/ui/sonner" {
  import type { FC } from "react";
  import type { ToasterProps } from "sonner";
  export const Toaster: FC<ToasterProps>;
}
