import EmptyScreenPage from "@/features/empty/EmptyScreenPage";
import { ErrorNotice } from "@/components/Notices";
import { TemplateCard } from "@/features/templates/TemplateCard";
import { useTemplates } from "@/features/templates/queries";

export default function TemplatesPage() {
  const templates = useTemplates();

  if (templates.data?.length === 0) return <EmptyScreenPage screen="templates" />;

  return (
    <div data-testid="templates-page">
      <h1 className="font-serif text-4xl sm:text-5xl tracking-tight">Templates</h1>
      <p className="mt-4 max-w-xl text-base text-muted-foreground leading-relaxed">
        Starting layouts for your emails. They take their colours, fonts and wordmark from your Brand settings.
      </p>
      {templates.isError && <ErrorNotice testId="templates-error" message={templates.error.message} onRetry={() => templates.refetch()} />}
      <div className="mt-10 grid gap-6 sm:grid-cols-2">
        {templates.isPending
          ? [0, 1, 2].map((i) => <div key={i} className="h-[440px] rounded-2xl border border-border bg-card" />)
          : templates.data?.map((t) => <TemplateCard key={t.id} template={t} />)}
      </div>
    </div>
  );
}
