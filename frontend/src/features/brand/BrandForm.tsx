import { FormEvent, useState } from "react";
import { toast } from "sonner";
import { Button } from "@/components/ui/button";
import { ColorField } from "@/features/brand/ColorField";
import { FontField } from "@/features/brand/FontField";
import { SocialLinksFields, socialError } from "@/features/brand/SocialLinksFields";
import { TextField } from "@/features/brand/TextField";
import { WordmarkColourField } from "@/features/brand/WordmarkColourField";
import { useSaveBrand } from "@/features/brand/queries";
import type { Brand, BrandSettings } from "@/features/brand/types";

const pick = ({ logo_url, wordmark_on_dark_url, wordmark_on_light_url, warnings, ...settings }: Brand): BrandSettings => settings;

export function BrandForm({ brand }: { brand: Brand }) {
  const [form, setForm] = useState<BrandSettings>(() => pick(brand));
  const save = useSaveBrand();
  const set = (patch: Partial<BrandSettings>) => setForm((f) => ({ ...f, ...patch }));
  const invalid = !form.display_name.trim() || Object.values(form.social).some((u) => socialError(u));

  function onSubmit(event: FormEvent) {
    event.preventDefault();
    save.mutate(form, {
      onSuccess: (saved) => (saved.warnings.length ? toast.warning(saved.warnings[0]) : toast.success("Brand saved. Every template now uses it.")),
      onError: (e) => toast.error(e.message),
    });
  }

  return (
    <form onSubmit={onSubmit} data-testid="brand-form" className="space-y-8 rounded-2xl border border-border bg-card p-6 sm:p-8">
      <div className="grid gap-5 sm:grid-cols-2">
        <TextField id="brand-name" label="Brand name" value={form.display_name} onChange={(v) => set({ display_name: v ?? "" })} hint="Used for your wordmark." />
        <TextField id="brand-sender" label="Sender name" value={form.sender_name} onChange={(v) => set({ sender_name: v })} hint="Who the email is from." />
        <TextField id="brand-reply-to" label="Reply-to email" type="email" value={form.reply_to_email} onChange={(v) => set({ reply_to_email: v })} />
        <TextField id="brand-address" label="Mailing address" value={form.mailing_address} onChange={(v) => set({ mailing_address: v })}
          hint="Required before you can send. Shown in every footer." />
      </div>
      <div className="grid gap-5 sm:grid-cols-3">
        <ColorField id="brand-text" label="Text colour" value={form.text_color} onChange={(v) => set({ text_color: v })} />
        <ColorField id="brand-primary" label="Accent colour" value={form.primary_color} onChange={(v) => set({ primary_color: v })} />
        <ColorField id="brand-soft" label="Soft background" value={form.secondary_color} onChange={(v) => set({ secondary_color: v })} />
      </div>
      <FontField value={form.display_font} onChange={(display_font) => set({ display_font })} />
      <WordmarkColourField value={form} onChange={set} />
      <SocialLinksFields value={form.social} onChange={(social) => set({ social })} />
      <Button type="submit" disabled={save.isPending || invalid} data-testid="brand-save-button" className="h-11 rounded-full px-6">
        {save.isPending ? "Saving…" : "Save brand"}
      </Button>
    </form>
  );
}
