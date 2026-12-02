import { useQuery } from "@tanstack/react-query";
import { apiGet } from "@/lib/api";
import { useWorkspace } from "@/features/workspace/WorkspaceProvider";
import type { TemplatePreview, TemplateSummary } from "@/features/templates/types";

// Keys include the workspace so one account never sees another account's cached previews.
export const useTemplates = () => {
  const { id } = useWorkspace();
  return useQuery({ queryKey: ["templates", id], queryFn: () => apiGet<TemplateSummary[]>("/templates") });
};

export const useTemplatePreview = (templateId: string) => {
  const { id } = useWorkspace();
  return useQuery({
    queryKey: ["template-preview", id, templateId],
    queryFn: () => apiGet<TemplatePreview>(`/templates/${templateId}/preview`),
  });
};
