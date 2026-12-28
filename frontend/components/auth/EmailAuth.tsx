"use client";

import { useState } from "react";
import { Button } from "@/components/ui/Button";
import { createClient } from "@/lib/supabase/client";

/** Email and password sign-up and sign-in. */
export function EmailAuth({ next = "/dashboard" }: { next?: string }) {
  const [mode, setMode] = useState<"up" | "in">("up");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function submit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const supabase = createClient();
    if (!supabase) return setError("Sign-in isn't configured yet.");
    const data = new FormData(e.currentTarget);
    const credentials = { email: String(data.get("email")), password: String(data.get("password")) };
    setBusy(true);
    setError(null);
    const res = mode === "up" ? await supabase.auth.signUp(credentials) : await supabase.auth.signInWithPassword(credentials);
    if (res.error || !res.data.session) {
      setError(res.error?.message ?? "That did not work. Try signing in instead.");
      setBusy(false);
      return;
    }
    window.location.assign(next);
  }

  const field = "mt-1 w-full rounded-md border border-line bg-surface px-3 py-2 text-sm";
  return (
    <form onSubmit={submit} className="space-y-3">
      <label className="block text-sm font-semibold">
        Email
        <input name="email" type="email" required autoComplete="email" className={field} />
      </label>
      <label className="block text-sm font-semibold">
        Password
        <input name="password" type="password" required minLength={8} autoComplete={mode === "up" ? "new-password" : "current-password"} className={field} />
      </label>
      <Button size="lg" className="w-full" type="submit" disabled={busy}>
        {busy ? "One moment…" : mode === "up" ? "Create account" : "Sign in"}
      </Button>
      {error && <p className="text-sm text-bad" role="alert">{error}</p>}
      <button type="button" className="text-sm text-link underline-offset-4 hover:underline" onClick={() => { setMode(mode === "up" ? "in" : "up"); setError(null); }}>
        {mode === "up" ? "I already have an account" : "Create a new account"}
      </button>
    </form>
  );
}
