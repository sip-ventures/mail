import { Input } from "@/components/ui/input";
import type { ButtonStyle, EmailButton } from "@/features/templates/types";

export const LABEL_MAX = 24;
const LINK_RE = /^(https:\/\/\S+\.\S+|mailto:\S+@\S+)$/i;
export const isValidLink = (url: string) => LINK_RE.test(url.trim());

type Props = { button: EmailButton; onChange: (next: EmailButton) => void };

export function ButtonEditor({ button, onChange }: Props) {
  const url = button.url ?? "";
  const linkState = !url ? "Link needed" : isValidLink(url) ? null : "Use a link starting with https:// or mailto:";
  return (
    <div data-testid={`button-editor-${button.id}`} className="space-y-3 border-t border-border pt-4 first:border-0 first:pt-0">
      <div>
        <div className="flex justify-between text-xs text-muted-foreground">
          <label htmlFor={`btn-label-${button.id}`}>Button text</label>
          <span data-testid={`button-counter-${button.id}`}>{button.label.length}/{LABEL_MAX}</span>
        </div>
        <Input id={`btn-label-${button.id}`} data-testid={`button-label-${button.id}`} maxLength={LABEL_MAX} value={button.label}
          onChange={(e: React.ChangeEvent<HTMLInputElement>) => onChange({ ...button, label: e.target.value })} className="mt-1 h-10 bg-background" />
      </div>
      <div>
        <label htmlFor={`btn-url-${button.id}`} className="text-xs text-muted-foreground">Link</label>
        <Input id={`btn-url-${button.id}`} data-testid={`button-url-${button.id}`} placeholder="https://" value={url}
          onChange={(e: React.ChangeEvent<HTMLInputElement>) => onChange({ ...button, url: e.target.value || null })} className="mt-1 h-10 bg-background" />
        {linkState && <p data-testid={`button-link-state-${button.id}`} className="mt-1 text-xs text-primary">{linkState}</p>}
      </div>
      <div className="flex gap-2" role="radiogroup" aria-label="Button style">
        {(["filled", "outline"] as ButtonStyle[]).map((style) => (
          <button key={style} type="button" role="radio" aria-checked={button.style === style} data-testid={`button-style-${button.id}-${style}`}
            onClick={() => onChange({ ...button, style })}
            className={`rounded-full border px-3 py-1 text-xs ${button.style === style ? "border-primary bg-primary text-primary-foreground" : "border-border"}`}>
            {style === "filled" ? "Filled" : "Outline"}
          </button>
        ))}
      </div>
    </div>
  );
}
