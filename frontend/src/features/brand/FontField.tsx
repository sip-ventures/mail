import { DISPLAY_FONTS, BrandSettings } from "@/features/brand/types";

type Props = { value: BrandSettings["display_font"]; onChange: (font: BrandSettings["display_font"]) => void };

export function FontField({ value, onChange }: Props) {
  return (
    <div>
      <p className="text-sm text-foreground/80">Display font</p>
      <div className="mt-3 grid gap-2 sm:grid-cols-2" role="radiogroup" aria-label="Display font">
        {DISPLAY_FONTS.map((font) => (
          <button key={font} type="button" role="radio" aria-checked={value === font} data-testid={`font-${font.replace(/\s+/g, "-").toLowerCase()}`}
            onClick={() => onChange(font)} style={{ fontFamily: `'${font}', Georgia, serif` }}
            className={`rounded-lg border px-4 py-3 text-left text-lg ${value === font ? "border-primary text-primary" : "border-border"}`}>
            {font}
          </button>
        ))}
      </div>
    </div>
  );
}
