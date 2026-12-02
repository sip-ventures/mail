export type Brand = {
  display_name: string;
  primary_color: string;
  secondary_color: string;
  logo_url: string | null;
  wordmark_on_dark_url: string | null;
  wordmark_on_light_url: string | null;
};

export type BrandUpdate = Pick<Brand, "display_name" | "primary_color" | "secondary_color">;
