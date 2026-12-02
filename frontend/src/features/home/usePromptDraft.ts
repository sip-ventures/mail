import { useState } from "react";

export type SavedPrompt = { text: string; savedAt: string };

// Stored per workspace in this browser; the schema has no prompt table yet.
const storageKey = (workspaceId: string) => `studio-mail:prompt:${workspaceId}`;

function read(workspaceId: string): SavedPrompt | null {
  const raw = localStorage.getItem(storageKey(workspaceId));
  return raw ? (JSON.parse(raw) as SavedPrompt) : null;
}

export function usePromptDraft(workspaceId: string) {
  const [saved, setSaved] = useState<SavedPrompt | null>(() => read(workspaceId));

  function save(text: string) {
    const next = { text, savedAt: new Date().toISOString() };
    localStorage.setItem(storageKey(workspaceId), JSON.stringify(next));
    setSaved(next);
  }

  function clear() {
    localStorage.removeItem(storageKey(workspaceId));
    setSaved(null);
  }

  return { saved, save, clear };
}
