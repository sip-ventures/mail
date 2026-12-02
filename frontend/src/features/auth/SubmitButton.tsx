import { Button } from "@/components/ui/button";

type Props = { busy: boolean; label: string; testId: string };

export function SubmitButton({ busy, label, testId }: Props) {
  return (
    <Button
      type="submit"
      disabled={busy}
      data-testid={testId}
      className="h-12 w-full rounded-full text-base transition-colors"
    >
      {busy ? "One moment…" : label}
    </Button>
  );
}
