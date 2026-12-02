import { FormEvent, useState } from "react";
import { toast } from "sonner";
import { Button } from "@/components/ui/button";
import { FormField } from "@/features/auth/FormField";
import { ColorField } from "@/features/brand/ColorField";
import { useSaveBrand } from "@/features/brand/queries";
import type { Brand } from "@/features/brand/types";

export function BrandForm({ brand }: { brand: Brand }) {
  const [name, setName] = useState(brand.display_name);
  const [primary, setPrimary] = useState(brand.primary_color);
  const [soft, setSoft] = useState(brand.secondary_color);
  const save = useSaveBrand();

  function onSubmit(event: FormEvent) {
    event.preventDefault();
    save.mutate(
      { display_name: name, primary_color: primary, secondary_color: soft },
      { onSuccess: () => toast.success("Brand saved. Every template now uses it."), onError: (e) => toast.error(e.message) },
    );
  }

  return (
    <form onSubmit={onSubmit} data-testid="brand-form" className="space-y-6 rounded-2xl border border-border bg-card p-6 sm:p-8">
      <FormField id="brand-name" label="Brand name (used for your wordmark)" value={name} onChange={setName} />
      <div className="grid gap-6 sm:grid-cols-2">
        <ColorField id="brand-primary" label="Accent colour" value={primary} onChange={setPrimary} />
        <ColorField id="brand-soft" label="Soft background" value={soft} onChange={setSoft} />
      </div>
      <Button type="submit" disabled={save.isPending} data-testid="brand-save-button" className="h-11 rounded-full px-6">
        {save.isPending ? "Saving…" : "Save brand"}
      </Button>
    </form>
  );
}
