import { keepPreviousData, useQuery } from "@tanstack/react-query";
import { apiGet, apiRequest } from "@/lib/api";
import { useWorkspace } from "@/features/workspace/WorkspaceProvider";
import type { ButtonOverrides, TemplatePreview, TemplateSummary } from "@/features/templates/types";

// Keys include the workspace so one account never sees another account's cached previews.
export const useTemplates = () => {
  const { id } = useWorkspace();
  return useQuery({ queryKey: ["templates", id], queryFn: () => apiGet<TemplateSummary[]>("/templates") });
};

export const useTemplatePreview = (templateId: string, buttons: ButtonOverrides = {}) => {
  const { id } = useWorkspace();
  return useQuery({
    queryKey: ["template-preview", id, templateId, buttons],
    queryFn: () => apiRequest<TemplatePreview>(`/templates/${templateId}/preview`, { method: "POST", json: { buttons } }),
    placeholderData: keepPreviousData,
    retry: false,
  });
};
