import { ReactElement } from "react";
import { Navigate, useLocation } from "react-router-dom";
import { FullPageLoader } from "@/components/FullPageLoader";
import { isVerified, useAuth } from "@/features/auth/AuthProvider";

export function RequireAuth({ children }: { children: ReactElement }) {
  const { session, loading } = useAuth();
  const location = useLocation();
  if (loading) return <FullPageLoader />;
  if (!session) return <Navigate to="/login" replace state={{ from: location.pathname }} />;
  if (!isVerified(session)) return <Navigate to="/check-inbox" replace state={{ email: session.user.email }} />;
  return children;
}

export function PublicOnly({ children }: { children: ReactElement }) {
  const { session, loading } = useAuth();
  const location = useLocation();
  if (loading) return <FullPageLoader />;
  if (isVerified(session)) {
    const from = (location.state as { from?: string } | null)?.from ?? "/";
    return <Navigate to={from} replace />;
  }
  return children;
}
