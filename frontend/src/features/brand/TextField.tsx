import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";

type Props = {
  id: string;
  label: string;
  value: string | null;
  onChange: (value: string | null) => void;
  type?: string;
  placeholder?: string;
  hint?: string;
  error?: string | null;
};

export function TextField({ id, label, value, onChange, type = "text", placeholder, hint, error }: Props) {
  return (
    <div className="space-y-2">
      <Label htmlFor={id} className="text-sm text-foreground/80">{label}</Label>
      <Input id={id} data-testid={`${id}-input`} type={type} value={value ?? ""} placeholder={placeholder}
        onChange={(e: React.ChangeEvent<HTMLInputElement>) => onChange(e.target.value || null)} className="h-11 rounded-lg bg-card" />
      {error ? <p data-testid={`${id}-error`} className="text-xs text-primary">{error}</p> : hint && <p className="text-xs text-muted-foreground">{hint}</p>}
    </div>
  );
}
