import { Button } from "@/components/ui/button";
import type { SavedPrompt } from "@/features/home/usePromptDraft";

type Props = { saved: SavedPrompt; onEdit: () => void; onNew: () => void };

export function SavedPromptCard({ saved, onEdit, onNew }: Props) {
  return (
    <section data-testid="saved-prompt-card" className="fade-up rounded-2xl border border-border bg-card p-6 sm:p-8">
      <span data-testid="ai-drafting-badge" className="inline-flex items-center gap-2 rounded-full border border-primary/30 bg-primary/5 px-3 py-1 font-mono text-[11px] uppercase tracking-[0.18em] text-primary">
        <span className="h-1.5 w-1.5 rounded-full bg-primary" />
        AI drafting arrives next
      </span>
      <h2 className="mt-5 font-serif text-2xl">Your prompt is saved</h2>
      <p className="mt-2 text-sm text-muted-foreground leading-relaxed">
        Nothing has been drafted or sent. In the next step, Studio Mail will turn this into a draft from your templates for you to edit and approve.
      </p>
      <blockquote data-testid="saved-prompt-text" className="mt-6 border-l-2 border-primary/50 pl-5 text-base leading-relaxed whitespace-pre-wrap">
        {saved.text}
      </blockquote>
      <p className="mt-4 text-xs text-muted-foreground" data-testid="saved-prompt-time">
        Saved on this device · {new Date(saved.savedAt).toLocaleString()}
      </p>
      <div className="mt-8 flex flex-wrap gap-3">
        <Button onClick={onEdit} data-testid="edit-prompt-button" className="rounded-full">Edit prompt</Button>
        <Button variant="outline" onClick={onNew} data-testid="new-prompt-button" className="rounded-full">Start a new one</Button>
      </div>
    </section>
  );
}
