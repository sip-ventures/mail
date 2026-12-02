export type Swatch = "gold" | "dark" | "light" | "custom";

export type WordmarkBand = { swatch: Swatch; custom: string | null };

export const NETWORKS = ["instagram", "facebook", "tiktok", "youtube", "linkedin", "x", "pinterest", "website"] as const;

export type Network = (typeof NETWORKS)[number];

export const DISPLAY_FONTS = ["Cinzel", "Playfair Display", "Cormorant Garamond", "EB Garamond"] as const;

export type BrandSettings = {
  display_name: string;
  sender_name: string | null;
  reply_to_email: string | null;
  mailing_address: string | null;
  text_color: string;
  primary_color: string;
  secondary_color: string;
  display_font: (typeof DISPLAY_FONTS)[number];
  wordmark_dark_band: WordmarkBand;
  wordmark_light_band: WordmarkBand;
  social: Record<Network, string | null>;
};

/** Payload sent to PUT /brand. Same shape as the editable settings. */
export type BrandUpdate = BrandSettings;

export type Brand = BrandSettings & {
  logo_url: string | null;
  wordmark_on_dark_url: string | null;
  wordmark_on_light_url: string | null;
  warnings: string[];
};
