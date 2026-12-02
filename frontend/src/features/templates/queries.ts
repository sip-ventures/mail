import { useQuery } from "@tanstack/react-query";
import { apiGet } from "@/lib/api";
import type { TemplatePreview, TemplateSummary } from "@/features/templates/types";

export const useTemplates = () =>
  useQuery({ queryKey: ["templates"], queryFn: () => apiGet<TemplateSummary[]>("/templates") });

export const useTemplatePreview = (id: string) =>
  useQuery({ queryKey: ["template-preview", id], queryFn: () => apiGet<TemplatePreview>(`/templates/${id}/preview`) });
