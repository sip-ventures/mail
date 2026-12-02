type Props = { tone: "error" | "info"; children: React.ReactNode; testId: string };

export function FormMessage({ tone, children, testId }: Props) {
  const styles = tone === "error" ? "border-primary/30 bg-primary/5 text-primary" : "border-border bg-secondary text-foreground/80";
  return (
    <div data-testid={testId} role={tone === "error" ? "alert" : "status"} className={`rounded-lg border px-4 py-3 text-sm ${styles}`}>
      {children}
    </div>
  );
}
