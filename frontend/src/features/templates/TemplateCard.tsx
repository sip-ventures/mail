import { Link } from "react-router-dom";
import { EmailFrame } from "@/features/templates/EmailFrame";
import { useTemplatePreview } from "@/features/templates/queries";
import type { TemplateSummary } from "@/features/templates/types";

const SCALE = 0.5;

export function TemplateCard({ template }: { template: TemplateSummary }) {
  const preview = useTemplatePreview(template.id);
  return (
    <Link
      to={`/templates/${template.id}`}
      data-testid={`template-card-${template.id}`}
      className="group block rounded-2xl border border-border bg-card p-4"
    >
      <div className="relative h-[360px] overflow-hidden rounded-xl bg-secondary">
        {preview.data ? (
          <div className="pointer-events-none absolute left-1/2 top-0 origin-top -translate-x-1/2" style={{ width: 600 * SCALE }}>
            <div style={{ width: 600, transform: `scale(${SCALE})`, transformOrigin: "top left" }}>
              <EmailFrame html={preview.data.html} width={600} title={`${template.name} thumbnail`} testId={`template-thumb-${template.id}`} fixedHeight={720} />
            </div>
          </div>
        ) : (
          <div className="absolute inset-0 bg-secondary" />
        )}
        {preview.isError && <p className="absolute inset-0 flex items-center justify-center p-6 text-center text-sm text-muted-foreground">Preview unavailable</p>}
      </div>
      <p className="eyebrow mt-5">{template.category ?? "Template"}</p>
      <p className="mt-1 font-serif text-2xl">{template.name}</p>
    </Link>
  );
}
