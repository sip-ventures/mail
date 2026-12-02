import { ChangeEvent, useRef } from "react";
import { toast } from "sonner";
import { Button } from "@/components/ui/button";
import { useRemoveLogo, useUploadLogo } from "@/features/brand/queries";
import type { Brand } from "@/features/brand/types";

export function LogoField({ brand }: { brand: Brand }) {
  const input = useRef<HTMLInputElement>(null);
  const upload = useUploadLogo();
  const remove = useRemoveLogo();
  const busy = upload.isPending || remove.isPending;

  function onFile(event: ChangeEvent<HTMLInputElement>) {
    const file = event.target.files?.[0];
    event.target.value = "";
    if (!file) return;
    upload.mutate(file, { onSuccess: () => toast.success("Logo uploaded"), onError: (e) => toast.error(e.message) });
  }

  return (
    <div data-testid="brand-logo-field" className="rounded-2xl border border-border bg-card p-6 sm:p-8">
      <p className="font-serif text-xl">Logo</p>
      <p className="mt-2 text-sm text-muted-foreground leading-relaxed">
        {brand.logo_url
          ? "Your uploaded logo is used in every email header and footer."
          : "No logo yet, so emails use a script wordmark made from your brand name. Upload a PNG, JPG or WebP (up to 2 MB) to replace it."}
      </p>
      <input ref={input} type="file" accept="image/png,image/jpeg,image/webp" onChange={onFile} className="hidden" data-testid="brand-logo-input" />
      <div className="mt-5 flex flex-wrap gap-3">
        <Button type="button" variant="outline" disabled={busy} onClick={() => input.current?.click()} data-testid="brand-logo-upload-button" className="rounded-full">
          {upload.isPending ? "Uploading…" : brand.logo_url ? "Replace logo" : "Upload logo"}
        </Button>
        {brand.logo_url && (
          <Button type="button" variant="ghost" disabled={busy} onClick={() => remove.mutate(undefined, { onSuccess: () => toast.success("Back to your wordmark"), onError: (e) => toast.error(e.message) })} data-testid="brand-logo-remove-button" className="rounded-full">
            Use wordmark instead
          </Button>
        )}
      </div>
    </div>
  );
}
