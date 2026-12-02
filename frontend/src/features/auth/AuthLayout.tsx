import { ReactNode } from "react";

const ARTWORK =
  "https://images.unsplash.com/photo-1747191092806-c7da11881986?crop=entropy&cs=srgb&fm=jpg&q=85&w=1400";

type Props = { eyebrow: string; title: string; subtitle: string; children: ReactNode; footer?: ReactNode };

export function AuthLayout({ eyebrow, title, subtitle, children, footer }: Props) {
  return (
    <div className="min-h-screen grid lg:grid-cols-[1.05fr_1fr] bg-background">
      <aside className="relative hidden lg:block overflow-hidden bg-secondary">
        <img src={ARTWORK} alt="Hand-sculpted clay bust on a pedestal" className="absolute inset-0 h-full w-full object-cover" />
        <div className="absolute inset-0 bg-gradient-to-t from-stone-950/60 via-transparent to-transparent" />
        <div className="absolute bottom-10 left-10 right-10 text-stone-50">
          <p className="font-serif text-3xl leading-snug max-w-md">“Every letter to a collector is a small exhibition.”</p>
          <p className="mt-4 font-mono text-[11px] tracking-[0.2em] uppercase text-stone-200">Studio Mail · for working artists</p>
        </div>
      </aside>
      <main className="flex items-center justify-center px-6 py-16 sm:px-12">
        <div className="w-full max-w-md fade-up">
          <p className="font-serif text-xl text-foreground mb-14">Studio Mail</p>
          <p className="eyebrow mb-4">{eyebrow}</p>
          <h1 className="font-serif text-4xl sm:text-5xl tracking-tight leading-[1.1]">{title}</h1>
          <p className="mt-4 text-base text-muted-foreground leading-relaxed">{subtitle}</p>
          <div className="mt-10">{children}</div>
          {footer && <div className="mt-10 text-sm text-muted-foreground">{footer}</div>}
        </div>
      </main>
    </div>
  );
}
