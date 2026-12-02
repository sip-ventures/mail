import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";

type Props = {
  id: string;
  label: string;
  type?: string;
  value: string;
  onChange: (value: string) => void;
  autoComplete?: string;
  minLength?: number;
};

export function FormField({ id, label, type = "text", value, onChange, autoComplete, minLength }: Props) {
  return (
    <div className="space-y-2">
      <Label htmlFor={id} className="text-sm text-foreground/80">{label}</Label>
      <Input
        id={id}
        data-testid={`${id}-input`}
        type={type}
        value={value}
        required
        minLength={minLength}
        autoComplete={autoComplete}
        onChange={(event: React.ChangeEvent<HTMLInputElement>) => onChange(event.target.value)}
        className="h-12 rounded-lg bg-card border-border focus-visible:ring-primary/40"
      />
    </div>
  );
}
