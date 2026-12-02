import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { apiGet, apiRequest } from "@/lib/api";
import { useWorkspace } from "@/features/workspace/WorkspaceProvider";
import type { Brand, BrandUpdate } from "@/features/brand/types";

export const useBrand = () => {
  const { id } = useWorkspace();
  return useQuery({ queryKey: ["brand", id], queryFn: () => apiGet<Brand>("/brand") });
};

function useBrandMutation<V>(run: (vars: V) => Promise<Brand>) {
  const queryClient = useQueryClient();
  const { id } = useWorkspace();
  return useMutation({
    mutationFn: run,
    onSuccess: (brand) => {
      queryClient.setQueryData(["brand", id], brand);
      queryClient.invalidateQueries({ queryKey: ["template-preview", id] });
    },
  });
}

export const useSaveBrand = () => useBrandMutation((body: BrandUpdate) => apiRequest<Brand>("/brand", { method: "PUT", json: body }));

export const useUploadLogo = () =>
  useBrandMutation((file: File) => {
    const form = new FormData();
    form.append("file", file);
    return apiRequest<Brand>("/brand/logo", { method: "POST", form });
  });

export const useRemoveLogo = () => useBrandMutation((_: void) => apiRequest<Brand>("/brand/logo", { method: "DELETE" }));
