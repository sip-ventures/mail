import { FormEvent, useState } from "react";
import { Link } from "react-router-dom";
import { authRedirect, supabase } from "@/lib/supabase";
import { AuthLayout } from "@/features/auth/AuthLayout";
import { FormField } from "@/features/auth/FormField";
import { FormMessage } from "@/features/auth/FormMessage";
import { SubmitButton } from "@/features/auth/SubmitButton";

export default function ForgotPasswordPage() {
  const [email, setEmail] = useState("");
  const [sentTo, setSentTo] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    setBusy(true);
    setError(null);
    const { error: resetError } = await supabase.auth.resetPasswordForEmail(email, { redirectTo: authRedirect("/reset-password") });
    setBusy(false);
    if (resetError) setError(resetError.message);
    else setSentTo(email);
  }

  return (
    <AuthLayout
      eyebrow="Password help"
      title="Reset your password"
      subtitle="Enter the email you signed up with and we'll send you a link to choose a new password."
      footer={<Link to="/login" data-testid="forgot-back-to-login-link" className="text-primary hover:underline">Back to sign in</Link>}
    >
      {sentTo ? (
        <FormMessage tone="info" testId="forgot-success-message">
          If an account exists for {sentTo}, a reset link is on its way. The link opens a page where you set a new password.
        </FormMessage>
      ) : (
        <form onSubmit={onSubmit} className="space-y-5" data-testid="forgot-form">
          {error && <FormMessage tone="error" testId="forgot-error">{error}</FormMessage>}
          <FormField id="forgot-email" label="Email" type="email" value={email} onChange={setEmail} autoComplete="email" />
          <SubmitButton busy={busy} label="Send reset link" testId="forgot-submit-button" />
        </form>
      )}
    </AuthLayout>
  );
}
