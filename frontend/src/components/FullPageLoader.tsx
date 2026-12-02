export function FullPageLoader({ label = "Opening your studio" }: { label?: string }) {
  return (
    <div data-testid="full-page-loader" className="min-h-screen flex flex-col items-center justify-center gap-4 bg-background">
      <span className="h-8 w-8 rounded-full border border-border border-t-primary animate-spin" />
      <p className="eyebrow">{label}</p>
    </div>
  );
}
