import { FormEvent } from "react";
import { ArrowUp } from "lucide-react";
import { Button } from "@/components/ui/button";

type Props = { value: string; onChange: (value: string) => void; onSave: () => void };

export function PromptBox({ value, onChange, onSave }: Props) {
  const empty = value.trim().length === 0;

  function onSubmit(event: FormEvent) {
    event.preventDefault();
    if (!empty) onSave();
  }

  return (
    <form
      onSubmit={onSubmit}
      data-testid="home-prompt-form"
      className="rounded-2xl border border-border bg-card p-5 sm:p-6 shadow-[0_1px_0_rgba(28,25,23,0.04)] transition-colors focus-within:border-foreground/40"
    >
      <label htmlFor="home-prompt" className="sr-only">What do you want to send?</label>
      <textarea
        id="home-prompt"
        data-testid="home-prompt-textarea"
        value={value}
        onChange={(event) => onChange(event.target.value)}
        placeholder="Describe the email in your own words — who it's for, what's happening, and anything it must include."
        className="w-full min-h-[180px] resize-none bg-transparent text-base sm:text-lg leading-relaxed placeholder:text-muted-foreground/70 focus:outline-none"
      />
      <div className="mt-4 flex items-center justify-between gap-4">
        <p className="text-xs text-muted-foreground" data-testid="home-prompt-count">{value.trim().length} characters</p>
        <Button type="submit" disabled={empty} data-testid="home-prompt-submit-button" className="rounded-full h-11 px-6 gap-2">
          Save prompt
          <ArrowUp className="h-4 w-4" strokeWidth={1.75} />
        </Button>
      </div>
    </form>
  );
}
