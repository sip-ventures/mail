import { useState } from "react";

export type SavedPrompt = { text: string; savedAt: string };

// Stored per workspace in this browser; the schema has no prompt table yet.
const PREFIX = "studio-mail:prompt:";
const storageKey = (workspaceId: string) => `${PREFIX}${workspaceId}`;

export function clearSavedPrompts(): void {
  Object.keys(localStorage)
    .filter((key) => key.startsWith(PREFIX))
    .forEach((key) => localStorage.removeItem(key));
}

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
