import { Button } from "@/components/ui/button";

type Props = { message: string; onRetry: () => void; testId: string };

export function ErrorNotice({ message, onRetry, testId }: Props) {
  return (
    <div data-testid={testId} role="alert" className="mt-8 rounded-2xl border border-primary/30 bg-primary/5 p-6">
      <p className="text-sm text-foreground">{message}</p>
      <Button variant="outline" onClick={onRetry} data-testid={`${testId}-retry`} className="mt-4 rounded-full">Try again</Button>
    </div>
  );
}

export function Warnings({ items }: { items: string[] }) {
  if (items.length === 0) return null;
  return (
    <div data-testid="warnings" role="status" className="mt-6 space-y-2">
      {items.map((w) => (
        <p key={w} className="rounded-lg border border-border bg-secondary px-4 py-3 text-sm text-foreground/80">{w}</p>
      ))}
    </div>
  );
}
