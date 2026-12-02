import { SUGGESTIONS } from "@/features/home/suggestions";

export function SuggestedActions({ onPick }: { onPick: (prompt: string) => void }) {
  return (
    <section className="mt-12" data-testid="home-suggestions">
      <p className="eyebrow mb-4">Or start from one of these</p>
      <div className="grid gap-3 sm:grid-cols-2">
        {SUGGESTIONS.map((suggestion, index) => (
          <button
            key={suggestion.id}
            type="button"
            onClick={() => onPick(suggestion.prompt)}
            data-testid={`suggested-action-${suggestion.id}`}
            style={{ animationDelay: `${index * 70}ms` }}
            className="fade-up group text-left rounded-xl border border-border bg-card px-5 py-4 transition-[border-color,transform] duration-200 hover:border-primary/40 hover:-translate-y-0.5"
          >
            <p className="font-serif text-lg group-hover:text-primary transition-colors">{suggestion.label}</p>
            <p className="mt-1 text-sm text-muted-foreground line-clamp-2">{suggestion.prompt}</p>
          </button>
        ))}
      </div>
    </section>
  );
}
