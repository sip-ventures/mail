import { useEffect, useState } from "react";
import { Link, useLocation } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { authRedirect, supabase } from "@/lib/supabase";
import { AuthLayout } from "@/features/auth/AuthLayout";
import { FormMessage } from "@/features/auth/FormMessage";

const COOLDOWN_SECONDS = 60;

export default function CheckInboxPage() {
  const email = (useLocation().state as { email?: string } | null)?.email;
  const [cooldown, setCooldown] = useState(0);
  const [message, setMessage] = useState<{ tone: "error" | "info"; text: string } | null>(null);

  useEffect(() => {
    if (cooldown === 0) return;
    const timer = setTimeout(() => setCooldown(cooldown - 1), 1000);
    return () => clearTimeout(timer);
  }, [cooldown]);

  async function resend() {
    if (!email) return;
    const { error } = await supabase.auth.resend({ type: "signup", email, options: { emailRedirectTo: authRedirect("/login") } });
    setMessage(error ? { tone: "error", text: error.message } : { tone: "info", text: "A fresh verification link is on its way." });
    if (!error) setCooldown(COOLDOWN_SECONDS);
  }

  return (
    <AuthLayout
      eyebrow="Verify your email"
      title="Check your inbox"
      subtitle={email ? `We sent a verification link to ${email}. Open it to activate your studio.` : "Open the verification link we emailed you to activate your studio."}
      footer={<>Verified already? <Link to="/login" data-testid="check-inbox-login-link" className="text-primary hover:underline">Sign in</Link></>}
    >
      <div className="space-y-5" data-testid="check-inbox-panel">
        {message && <FormMessage tone={message.tone} testId="check-inbox-message">{message.text}</FormMessage>}
        <p className="text-sm text-muted-foreground leading-relaxed">
          The app stays closed until your email is verified. If nothing arrives in a few minutes, check your spam folder.
        </p>
        {email && (
          <Button variant="outline" onClick={resend} disabled={cooldown > 0} data-testid="check-inbox-resend-button" className="h-12 w-full rounded-full">
            {cooldown > 0 ? `Resend available in ${cooldown}s` : "Resend verification email"}
          </Button>
        )}
      </div>
    </AuthLayout>
  );
}
