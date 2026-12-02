import { FormEvent, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { supabase } from "@/lib/supabase";
import { readLinkError } from "@/lib/linkError";
import { AuthLayout } from "@/features/auth/AuthLayout";
import { FormField } from "@/features/auth/FormField";
import { FormMessage } from "@/features/auth/FormMessage";
import { SubmitButton } from "@/features/auth/SubmitButton";

export default function LoginPage() {
  const navigate = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(readLinkError);
  const [busy, setBusy] = useState(false);

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    setBusy(true);
    setError(null);
    const { error: signInError } = await supabase.auth.signInWithPassword({ email, password });
    setBusy(false);
    if (!signInError) return;
    if (signInError.code === "email_not_confirmed") {
      navigate("/check-inbox", { state: { email } });
      return;
    }
    setError(signInError.message);
  }

  return (
    <AuthLayout
      eyebrow="Sign in"
      title="Welcome back to the studio"
      subtitle="Draft, refine and send letters to the people who follow your work."
      footer={<>New here? <Link to="/signup" data-testid="login-signup-link" className="text-primary hover:underline">Create an account</Link></>}
    >
      <form onSubmit={onSubmit} className="space-y-5" data-testid="login-form">
        {error && <FormMessage tone="error" testId="login-error">{error}</FormMessage>}
        <FormField id="login-email" label="Email" type="email" value={email} onChange={setEmail} autoComplete="email" />
        <FormField id="login-password" label="Password" type="password" value={password} onChange={setPassword} autoComplete="current-password" />
        <div className="flex justify-end">
          <Link to="/forgot-password" data-testid="login-forgot-password-link" className="text-sm text-muted-foreground hover:text-primary transition-colors">
            Forgot password?
          </Link>
        </div>
        <SubmitButton busy={busy} label="Sign in" testId="login-submit-button" />
      </form>
    </AuthLayout>
  );
}
