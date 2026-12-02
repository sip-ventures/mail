// Supabase puts failures from email links (expired, already used) in the URL hash.
export function readLinkError(): string | null {
  const params = new URLSearchParams(window.location.hash.slice(1));
  return params.get("error_description")?.replace(/\+/g, " ") ?? null;
}
