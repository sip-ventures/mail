import { TextField } from "@/features/brand/TextField";
import { NETWORKS, Network } from "@/features/brand/types";

const LABELS: Record<Network, string> = {
  instagram: "Instagram", facebook: "Facebook", tiktok: "TikTok", youtube: "YouTube",
  linkedin: "LinkedIn", x: "X", pinterest: "Pinterest", website: "Website",
};
const HTTPS_RE = /^https:\/\/\S+\.\S+$/;

export const socialError = (url: string | null) => (url && !HTTPS_RE.test(url) ? "Use a full link starting with https://" : null);

type Props = { value: Record<Network, string | null>; onChange: (next: Record<Network, string | null>) => void };

export function SocialLinksFields({ value, onChange }: Props) {
  return (
    <div data-testid="social-links-fields">
      <p className="text-sm text-foreground/80">Social links</p>
      <p className="mt-1 text-xs text-muted-foreground">Only the links you fill in appear as icons in your email footer.</p>
      <div className="mt-4 grid gap-4 sm:grid-cols-2">
        {NETWORKS.map((n) => (
          <TextField key={n} id={`social-${n}`} label={LABELS[n]} value={value[n]} placeholder="https://" error={socialError(value[n])}
            onChange={(url) => onChange({ ...value, [n]: url })} />
        ))}
      </div>
    </div>
  );
}
