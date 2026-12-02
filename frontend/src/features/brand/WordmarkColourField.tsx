import type { BrandSettings, Swatch, WordmarkBand } from "@/features/brand/types";

const SWATCHES: { id: Swatch; label: string }[] = [
  { id: "gold", label: "Gold" }, { id: "dark", label: "Dark" }, { id: "light", label: "Light" }, { id: "custom", label: "Custom" },
];
const DARK_BAND = "#202020";

export function bandColor(band: WordmarkBand, accent: string): string {
  return { gold: accent, dark: DARK_BAND, light: "#FFFFFF", custom: band.custom ?? DARK_BAND }[band.swatch];
}

type BandProps = { id: string; title: string; bg: string; band: WordmarkBand; accent: string; name: string; onChange: (b: WordmarkBand) => void };

function BandPicker({ id, title, bg, band, accent, name, onChange }: BandProps) {
  return (
    <div className="rounded-xl border border-border overflow-hidden">
      <div data-testid={`wordmark-live-${id}`} className="flex h-24 items-center justify-center px-4" style={{ backgroundColor: bg }}>
        <span style={{ fontFamily: "'Great Vibes', cursive", fontSize: 36, color: bandColor(band, accent) }}>{name}</span>
      </div>
      <div className="p-4">
        <p className="text-sm">{title}</p>
        <div className="mt-3 flex flex-wrap items-center gap-2" role="radiogroup" aria-label={title}>
          {SWATCHES.map((s) => (
            <button key={s.id} type="button" role="radio" aria-checked={band.swatch === s.id} data-testid={`wordmark-${id}-${s.id}`}
              onClick={() => onChange({ swatch: s.id, custom: s.id === "custom" ? band.custom ?? accent : null })}
              className={`flex items-center gap-2 rounded-full border px-3 py-1.5 text-xs ${band.swatch === s.id ? "border-primary text-primary" : "border-border"}`}>
              <span className="h-3.5 w-3.5 rounded-full border border-border" style={{ backgroundColor: bandColor({ swatch: s.id, custom: band.custom }, accent) }} />
              {s.label}
            </button>
          ))}
          {band.swatch === "custom" && (
            <input type="color" aria-label={`${title} custom colour`} data-testid={`wordmark-${id}-custom-picker`} value={band.custom ?? accent}
              onChange={(e) => onChange({ swatch: "custom", custom: e.target.value.toUpperCase() })} className="h-8 w-10 rounded border border-border" />
          )}
        </div>
      </div>
    </div>
  );
}

type Props = { value: BrandSettings; onChange: (patch: Partial<BrandSettings>) => void };

export function WordmarkColourField({ value, onChange }: Props) {
  const shared = { accent: value.primary_color, name: value.display_name || "Your name" };
  return (
    <div data-testid="wordmark-colour-field" className="space-y-3">
      <p className="text-sm text-foreground/80">Wordmark colour</p>
      <div className="grid gap-4 sm:grid-cols-2">
        <BandPicker id="dark" title="On dark bands" bg={DARK_BAND} band={value.wordmark_dark_band} {...shared} onChange={(b) => onChange({ wordmark_dark_band: b })} />
        <BandPicker id="light" title="On light bands" bg="#FFFFFF" band={value.wordmark_light_band} {...shared} onChange={(b) => onChange({ wordmark_light_band: b })} />
      </div>
    </div>
  );
}
