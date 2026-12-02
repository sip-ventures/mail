import { useState } from "react";
import { Link, useParams } from "react-router-dom";
import { ArrowLeft } from "lucide-react";
import { ErrorNotice, Warnings } from "@/components/Notices";
import { useTemplatePreview } from "@/features/templates/queries";
import { PreviewMode, PreviewTabs } from "@/features/templates/PreviewTabs";
import { PreviewStage } from "@/features/templates/PreviewStage";
import { PendingPanel } from "@/features/templates/PendingPanel";
import { ButtonsPanel } from "@/features/templates/ButtonsPanel";
import type { ButtonOverrides } from "@/features/templates/types";

export default function TemplatePreviewPage() {
  const { templateId = "" } = useParams();
  const [overrides, setOverrides] = useState<ButtonOverrides>({});
  const preview = useTemplatePreview(templateId, overrides);
  const [mode, setMode] = useState<PreviewMode>("desktop");
  const data = preview.data;

  return (
    <div data-testid="template-preview-page">
      <Link to="/templates" data-testid="preview-back-link" className="inline-flex items-center gap-2 text-sm text-muted-foreground">
        <ArrowLeft className="h-4 w-4" strokeWidth={1.5} /> All templates
      </Link>
      {preview.isPending && <div className="mt-8 h-[600px] rounded-2xl bg-card" />}
      {preview.isError && <ErrorNotice testId="preview-error" message={preview.error.message} onRetry={() => preview.refetch()} />}
      {data && (
        <>
          <h1 data-testid="preview-template-name" className="mt-6 font-serif text-4xl sm:text-5xl tracking-tight">{data.name}</h1>
          <p className="mt-3 text-sm text-muted-foreground">
            <span className="eyebrow mr-2">Inbox preview</span>
            <span data-testid="preview-inbox-text">{data.preview_text}</span>
          </p>
          <Warnings items={data.warnings} />
          <div className="mt-8 mb-6"><PreviewTabs mode={mode} onChange={setMode} /></div>
          <PreviewStage mode={mode} preview={data} />
          <div className="mt-6 grid gap-6 md:grid-cols-2 items-start">
            <>
              <PendingPanel items={data.pending} />
              <ButtonsPanel key={data.id} buttons={data.buttons} onApply={setOverrides} busy={preview.isFetching} />
            </>
          </div>
        </>
      )}
    </div>
  );
}
