import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";

type Props = { id: string; label: string; value: string; onChange: (value: string) => void };

export function ColorField({ id, label, value, onChange }: Props) {
  return (
    <div className="space-y-2">
      <Label htmlFor={id} className="text-sm text-foreground/80">{label}</Label>
      <div className="flex items-center gap-3">
        <input
          type="color"
          aria-label={`${label} picker`}
          data-testid={`${id}-picker`}
          value={value}
          onChange={(event) => onChange(event.target.value.toUpperCase())}
          className="h-12 w-12 cursor-pointer rounded-lg border border-border bg-card p-1"
        />
        <Input
          id={id}
          data-testid={`${id}-input`}
          value={value}
          required
          pattern="^#[0-9A-Fa-f]{6}$"
          onChange={(event: React.ChangeEvent<HTMLInputElement>) => onChange(event.target.value)}
          className="h-12 w-36 rounded-lg bg-card font-mono uppercase"
        />
      </div>
    </div>
  );
}
