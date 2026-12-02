import { useState } from "react";
import { Button } from "@/components/ui/button";
import { ButtonEditor, isValidLink } from "@/features/templates/ButtonEditor";
import type { ButtonOverrides, EmailButton } from "@/features/templates/types";

type Props = { buttons: EmailButton[]; onApply: (overrides: ButtonOverrides) => void; busy: boolean };

export function ButtonsPanel({ buttons, onApply, busy }: Props) {
  const [draft, setDraft] = useState<EmailButton[]>(buttons);
  const invalid = draft.some((b) => !b.label.trim() || (b.url && !isValidLink(b.url)));

  function apply() {
    onApply(Object.fromEntries(draft.map((b) => [b.id, { label: b.label.trim(), url: b.url?.trim() || null, style: b.style }])));
  }

  return (
    <section data-testid="buttons-panel" className="rounded-2xl border border-border bg-card p-6">
      <p className="font-serif text-xl">Buttons</p>
      <p className="mt-1 text-xs text-muted-foreground">Changes show in this preview. Saving arrives with the editor.</p>
      <div className="mt-5 space-y-4">
        {draft.map((b) => (
          <ButtonEditor key={b.id} button={b} onChange={(next) => setDraft(draft.map((x) => (x.id === next.id ? next : x)))} />
        ))}
      </div>
      <Button onClick={apply} disabled={busy || invalid} data-testid="buttons-apply" className="mt-6 w-full rounded-full">
        {busy ? "Updating…" : "Update preview"}
      </Button>
    </section>
  );
}
