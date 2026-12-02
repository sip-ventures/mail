import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { apiGet, apiRequest } from "@/lib/api";
import type { Brand, BrandUpdate } from "@/features/brand/types";

export const useBrand = () => useQuery({ queryKey: ["brand"], queryFn: () => apiGet<Brand>("/brand") });

function useBrandMutation<V>(run: (vars: V) => Promise<Brand>) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: run,
    onSuccess: (brand) => {
      queryClient.setQueryData(["brand"], brand);
      queryClient.invalidateQueries({ queryKey: ["template-preview"] });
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
