import { BrandForm } from "@/features/brand/BrandForm";
import { LogoField } from "@/features/brand/LogoField";
import { WordmarkPreview } from "@/features/brand/WordmarkPreview";
import { useBrand } from "@/features/brand/queries";

export default function BrandPage() {
  const brand = useBrand();
  return (
    <div data-testid="brand-page" className="fade-up">
      <h1 className="font-serif text-4xl sm:text-5xl tracking-tight">Brand</h1>
      <p className="mt-4 max-w-xl text-base text-muted-foreground leading-relaxed">
        Your name, colours and logo. Change them here and every template follows.
      </p>
      {brand.isPending && <div className="mt-10 h-96 animate-pulse rounded-2xl bg-card" />}
      {brand.isError && <p data-testid="brand-error" className="mt-8 text-sm text-primary">{brand.error.message}</p>}
      {brand.data && (
        <div className="mt-10 space-y-6">
          <WordmarkPreview brand={brand.data} />
          <BrandForm brand={brand.data} />
          <LogoField brand={brand.data} />
        </div>
      )}
    </div>
  );
}
