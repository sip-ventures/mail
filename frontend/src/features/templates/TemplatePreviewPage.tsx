import { useState } from "react";
import { Link, useParams } from "react-router-dom";
import { ArrowLeft } from "lucide-react";
import { useTemplatePreview } from "@/features/templates/queries";
import { PreviewMode, PreviewTabs } from "@/features/templates/PreviewTabs";
import { PreviewStage } from "@/features/templates/PreviewStage";

export default function TemplatePreviewPage() {
  const { templateId = "" } = useParams();
  const preview = useTemplatePreview(templateId);
  const [mode, setMode] = useState<PreviewMode>("desktop");

  return (
    <div data-testid="template-preview-page" className="fade-up">
      <Link to="/templates" data-testid="preview-back-link" className="inline-flex items-center gap-2 text-sm text-muted-foreground hover:text-primary transition-colors">
        <ArrowLeft className="h-4 w-4" strokeWidth={1.5} /> All templates
      </Link>
      {preview.isPending && <div className="mt-8 h-[600px] animate-pulse rounded-2xl bg-card" />}
      {preview.isError && <p data-testid="preview-error" className="mt-8 text-sm text-primary">{preview.error.message}</p>}
      {preview.data && (
        <>
          <h1 data-testid="preview-template-name" className="mt-6 font-serif text-4xl sm:text-5xl tracking-tight">{preview.data.name}</h1>
          <p className="mt-3 text-sm text-muted-foreground">
            <span className="eyebrow mr-2">Inbox preview</span>
            <span data-testid="preview-inbox-text">{preview.data.preview_text}</span>
          </p>
          <div className="mt-8 mb-6"><PreviewTabs mode={mode} onChange={setMode} /></div>
          <PreviewStage mode={mode} preview={preview.data} />
        </>
      )}
    </div>
  );
}
