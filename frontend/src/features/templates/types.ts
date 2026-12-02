export type TemplateSummary = { id: string; name: string; category: string | null; is_system: boolean; block_count: number };

export type PendingField = { block_id: string; field: string; label: string; reason: "sample" | "link_needed" | "brand" };

export type ButtonStyle = "filled" | "outline";

export type EmailButton = { id: string; label: string; url: string | null; style: ButtonStyle };

export type ButtonOverrides = Record<string, { label: string; url: string | null; style: ButtonStyle }>;

export type TemplatePreview = {
  id: string;
  name: string;
  preview_text: string;
  html: string;
  text: string;
  pending: PendingField[];
  buttons: EmailButton[];
  warnings: string[];
};
