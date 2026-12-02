import type { PendingField } from "@/features/templates/types";

const REASON = { sample: "Needs your input", link_needed: "Link needed", brand: "Needs your input" };

export function PendingPanel({ items }: { items: PendingField[] }) {
  return (
    <section data-testid="pending-panel" className="rounded-2xl border border-border bg-card p-6">
      <p className="font-serif text-xl">Before sending</p>
      {items.length === 0 ? (
        <p className="mt-2 text-sm text-muted-foreground" data-testid="pending-none">Everything is filled in.</p>
      ) : (
        <ul className="mt-4 space-y-3">
          {items.map((p) => (
            <li key={`${p.block_id}.${p.field}`} data-testid={`pending-${p.block_id}-${p.field}`} className="flex items-start justify-between gap-3 text-sm">
              <span>{p.label}</span>
              <span className="shrink-0 rounded-full border border-primary/30 bg-primary/5 px-2.5 py-0.5 text-xs text-primary">{REASON[p.reason]}</span>
            </li>
          ))}
        </ul>
      )}
      <p className="mt-4 text-xs text-muted-foreground">These notes appear here only, never in the email.</p>
    </section>
  );
}
