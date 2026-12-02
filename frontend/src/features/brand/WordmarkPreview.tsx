import type { Brand } from "@/features/brand/types";

export function WordmarkPreview({ brand }: { brand: Brand }) {
  const variants = [
    { id: "dark", label: "On dark", bg: "#202020", url: brand.logo_url ?? brand.wordmark_on_dark_url },
    { id: "light", label: "On light", bg: "#FFFFFF", url: brand.logo_url ?? brand.wordmark_on_light_url },
  ];
  return (
    <div className="grid gap-4 sm:grid-cols-2">
      {variants.map((v) => (
        <figure key={v.id} className="rounded-xl border border-border overflow-hidden">
          <div className="flex h-28 items-center justify-center px-4" style={{ backgroundColor: v.bg }}>
            {v.url && <img data-testid={`brand-wordmark-${v.id}`} src={v.url} alt={brand.display_name} className="max-h-16 max-w-full" />}
          </div>
          <figcaption className="eyebrow px-4 py-2">{v.label}</figcaption>
        </figure>
      ))}
    </div>
  );
}
