import { Link } from "react-router-dom";
import { EmailFrame } from "@/features/templates/EmailFrame";
import { useTemplatePreview } from "@/features/templates/queries";
import type { TemplateSummary } from "@/features/templates/types";

const SCALE = 0.5;

export function TemplateCard({ template, index }: { template: TemplateSummary; index: number }) {
  const preview = useTemplatePreview(template.id);
  return (
    <Link
      to={`/templates/${template.id}`}
      data-testid={`template-card-${template.id}`}
      style={{ animationDelay: `${index * 80}ms` }}
      className="fade-up group block rounded-2xl border border-border bg-card p-4 transition-[border-color,transform] duration-200 hover:-translate-y-0.5 hover:border-primary/40"
    >
      <div className="relative h-[360px] overflow-hidden rounded-xl bg-secondary">
        {preview.data ? (
          <div className="pointer-events-none absolute left-1/2 top-0 origin-top -translate-x-1/2" style={{ width: 600 * SCALE }}>
            <div style={{ width: 600, transform: `scale(${SCALE})`, transformOrigin: "top left" }}>
              <EmailFrame html={preview.data.html} width={600} title={`${template.name} thumbnail`} testId={`template-thumb-${template.id}`} fixedHeight={720} />
            </div>
          </div>
        ) : (
          <div className="absolute inset-0 animate-pulse bg-secondary" />
        )}
        {preview.isError && <p className="absolute inset-0 flex items-center justify-center p-6 text-center text-sm text-muted-foreground">Preview unavailable</p>}
      </div>
      <p className="eyebrow mt-5">{template.category ?? "Template"}</p>
      <p className="mt-1 font-serif text-2xl group-hover:text-primary transition-colors">{template.name}</p>
    </Link>
  );
}
