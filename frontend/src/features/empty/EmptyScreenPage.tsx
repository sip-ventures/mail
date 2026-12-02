import { EMPTY_SCREENS, EmptyScreenKey } from "@/features/empty/emptyScreens";

export default function EmptyScreenPage({ screen }: { screen: EmptyScreenKey }) {
  const { title, tag, heading, body, icon: Icon } = EMPTY_SCREENS[screen];
  return (
    <div key={screen} className="fade-up">
      <h1 className="font-serif text-4xl sm:text-5xl tracking-tight">{title}</h1>
      <section
        data-testid={`empty-state-${screen}`}
        className="mt-10 rounded-2xl border border-dashed border-border bg-card/60 px-6 py-16 sm:px-12 sm:py-20"
      >
        <p className="eyebrow">{tag}</p>
        <div className="mt-8 flex h-14 w-14 items-center justify-center rounded-full border border-border bg-background">
          <Icon className="h-6 w-6 text-primary" strokeWidth={1.25} />
        </div>
        <h2 className="mt-6 font-serif text-2xl sm:text-3xl">{heading}</h2>
        <p className="mt-3 max-w-lg text-base text-muted-foreground leading-relaxed">{body}</p>
        <p data-testid={`empty-state-note-${screen}`} className="mt-8 text-xs text-muted-foreground">
          This area opens in a later step.
        </p>
      </section>
    </div>
  );
}
