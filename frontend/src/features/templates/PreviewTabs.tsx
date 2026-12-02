export type PreviewMode = "desktop" | "mobile" | "text";

const MODES: { id: PreviewMode; label: string }[] = [
  { id: "desktop", label: "Desktop" },
  { id: "mobile", label: "Mobile" },
  { id: "text", label: "Plain text" },
];

export function PreviewTabs({ mode, onChange }: { mode: PreviewMode; onChange: (mode: PreviewMode) => void }) {
  return (
    <div role="tablist" className="inline-flex rounded-full border border-border bg-card p-1" data-testid="preview-tabs">
      {MODES.map(({ id, label }) => (
        <button
          key={id}
          role="tab"
          type="button"
          aria-selected={mode === id}
          onClick={() => onChange(id)}
          data-testid={`preview-tab-${id}`}
          className={`rounded-full px-4 py-2 text-sm transition-colors ${mode === id ? "bg-primary text-primary-foreground" : "text-muted-foreground hover:text-foreground"}`}
        >
          {label}
        </button>
      ))}
    </div>
  );
}
