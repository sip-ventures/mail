import { FormEvent, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { toast } from "sonner";
import { supabase } from "@/lib/supabase";
import { isRecoverySession } from "@/lib/recovery";
import { readLinkError } from "@/lib/linkError";
import { FullPageLoader } from "@/components/FullPageLoader";
import { useAuth } from "@/features/auth/AuthProvider";
import { AuthLayout } from "@/features/auth/AuthLayout";
import { FormField } from "@/features/auth/FormField";
import { FormMessage } from "@/features/auth/FormMessage";
import { SubmitButton } from "@/features/auth/SubmitButton";

export default function ResetPasswordPage() {
  const { session, loading } = useAuth();
  const navigate = useNavigate();
  const [password, setPassword] = useState("");
  const [confirm, setConfirm] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [linkError] = useState(readLinkError);

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    if (password !== confirm) {
      setError("The two passwords don't match.");
      return;
    }
    setBusy(true);
    setError(null);
    const { error: updateError } = await supabase.auth.updateUser({ password });
    setBusy(false);
    if (updateError) {
      setError(updateError.message);
      return;
    }
    toast.success("Password updated");
    navigate("/", { replace: true });
  }

  if (loading) return <FullPageLoader label="Checking your reset link" />;

  return (
    <AuthLayout
      eyebrow="New password"
      title="Choose a new password"
      subtitle="Pick something at least 8 characters long that you don't use elsewhere."
      footer={<Link to="/login" data-testid="reset-back-to-login-link" className="text-primary hover:underline">Back to sign in</Link>}
    >
      {!isRecoverySession(session) ? (
        <div className="space-y-5">
          <FormMessage tone="error" testId="reset-link-invalid">
            {linkError ?? "This reset link has expired or was already used."}
          </FormMessage>
          <Link to="/forgot-password" data-testid="reset-request-new-link" className="text-sm text-primary hover:underline">Request a new link</Link>
        </div>
      ) : (
        <form onSubmit={onSubmit} className="space-y-5" data-testid="reset-form">
          {error && <FormMessage tone="error" testId="reset-error">{error}</FormMessage>}
          <FormField id="reset-password" label="New password" type="password" value={password} onChange={setPassword} autoComplete="new-password" minLength={8} />
          <FormField id="reset-confirm" label="Confirm new password" type="password" value={confirm} onChange={setConfirm} autoComplete="new-password" minLength={8} />
          <SubmitButton busy={busy} label="Save new password" testId="reset-submit-button" />
        </form>
      )}
    </AuthLayout>
  );
}
