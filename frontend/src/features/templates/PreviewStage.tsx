import { EmailFrame } from "@/features/templates/EmailFrame";
import type { PreviewMode } from "@/features/templates/PreviewTabs";
import type { TemplatePreview } from "@/features/templates/types";

export function PreviewStage({ mode, preview }: { mode: PreviewMode; preview: TemplatePreview }) {
  if (mode === "text") {
    return (
      <pre data-testid="preview-plain-text" className="max-w-2xl whitespace-pre-wrap rounded-2xl border border-border bg-card p-6 sm:p-8 font-mono text-[13px] leading-relaxed text-foreground/80">
        {preview.text}
      </pre>
    );
  }
  if (mode === "mobile") {
    return (
      <div data-testid="preview-mobile-frame" className="mx-auto w-fit rounded-[2.5rem] border border-border bg-foreground p-3 shadow-sm">
        <div className="h-[720px] overflow-y-auto rounded-[2rem] bg-background">
          <EmailFrame key="mobile" html={preview.html} width={375} title={`${preview.name} on mobile`} testId="preview-mobile-iframe" />
        </div>
      </div>
    );
  }
  return (
    <div data-testid="preview-desktop-frame" className="overflow-x-auto rounded-2xl border border-border bg-card">
      <EmailFrame key="desktop" html={preview.html} width="100%" title={`${preview.name} on desktop`} testId="preview-desktop-iframe" />
    </div>
  );
}
