import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import { Toaster } from "@/components/ui/sonner";
import { AuthProvider } from "@/features/auth/AuthProvider";
import { PublicOnly, RequireAuth } from "@/features/auth/RouteGuards";
import LoginPage from "@/features/auth/LoginPage";
import SignupPage from "@/features/auth/SignupPage";
import CheckInboxPage from "@/features/auth/CheckInboxPage";
import ForgotPasswordPage from "@/features/auth/ForgotPasswordPage";
import ResetPasswordPage from "@/features/auth/ResetPasswordPage";
import { WorkspaceProvider } from "@/features/workspace/WorkspaceProvider";
import { AppShell } from "@/features/shell/AppShell";
import HomePage from "@/features/home/HomePage";
import EmptyScreenPage from "@/features/empty/EmptyScreenPage";
import { EMPTY_SCREENS, EmptyScreenKey } from "@/features/empty/emptyScreens";

const EMPTY_KEYS = Object.keys(EMPTY_SCREENS) as EmptyScreenKey[];

export default function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Routes>
          <Route path="/login" element={<PublicOnly><LoginPage /></PublicOnly>} />
          <Route path="/signup" element={<PublicOnly><SignupPage /></PublicOnly>} />
          <Route path="/check-inbox" element={<PublicOnly><CheckInboxPage /></PublicOnly>} />
          <Route path="/forgot-password" element={<PublicOnly><ForgotPasswordPage /></PublicOnly>} />
          <Route path="/reset-password" element={<ResetPasswordPage />} />
          <Route
            element={
              <RequireAuth>
                <WorkspaceProvider>
                  <AppShell />
                </WorkspaceProvider>
              </RequireAuth>
            }
          >
            <Route index element={<HomePage />} />
            {EMPTY_KEYS.map((key) => (
              <Route key={key} path={key} element={<EmptyScreenPage screen={key} />} />
            ))}
          </Route>
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </BrowserRouter>
      <Toaster position="top-center" />
    </AuthProvider>
  );
}
