import { FormEvent, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { authRedirect, supabase } from "@/lib/supabase";
import { AuthLayout } from "@/features/auth/AuthLayout";
import { FormField } from "@/features/auth/FormField";
import { FormMessage } from "@/features/auth/FormMessage";
import { SubmitButton } from "@/features/auth/SubmitButton";

export default function SignupPage() {
  const navigate = useNavigate();
  const [fullName, setFullName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    setBusy(true);
    setError(null);
    const { error: signUpError } = await supabase.auth.signUp({
      email,
      password,
      options: { emailRedirectTo: authRedirect("/login"), data: { full_name: fullName } },
    });
    setBusy(false);
    if (signUpError) {
      setError(signUpError.message);
      return;
    }
    navigate("/check-inbox", { state: { email } });
  }

  return (
    <AuthLayout
      eyebrow="Create account"
      title="Open your studio"
      subtitle="Your workspace is created the moment you sign up. Verify your email to step inside."
      footer={<>Already have an account? <Link to="/login" data-testid="signup-login-link" className="text-primary hover:underline">Sign in</Link></>}
    >
      <form onSubmit={onSubmit} className="space-y-5" data-testid="signup-form">
        {error && <FormMessage tone="error" testId="signup-error">{error}</FormMessage>}
        <FormField id="signup-name" label="Your name" value={fullName} onChange={setFullName} autoComplete="name" />
        <FormField id="signup-email" label="Email" type="email" value={email} onChange={setEmail} autoComplete="email" />
        <FormField id="signup-password" label="Password (at least 8 characters)" type="password" value={password} onChange={setPassword} autoComplete="new-password" minLength={8} />
        <SubmitButton busy={busy} label="Create account" testId="signup-submit-button" />
      </form>
    </AuthLayout>
  );
}
