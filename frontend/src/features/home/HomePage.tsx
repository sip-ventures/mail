import { useState } from "react";
import { useWorkspace } from "@/features/workspace/WorkspaceProvider";
import { usePromptDraft } from "@/features/home/usePromptDraft";
import { PromptBox } from "@/features/home/PromptBox";
import { SuggestedActions } from "@/features/home/SuggestedActions";
import { SavedPromptCard } from "@/features/home/SavedPromptCard";

export default function HomePage() {
  const workspace = useWorkspace();
  const { saved, save, clear } = usePromptDraft(workspace.id);
  const [text, setText] = useState(saved?.text ?? "");
  const [editing, setEditing] = useState(!saved);
  const firstName = workspace.full_name?.split(" ")[0];

  function onSave() {
    save(text.trim());
    setEditing(false);
  }

  function onNew() {
    clear();
    setText("");
    setEditing(true);
  }

  return (
    <div data-testid="home-page" className="fade-up">
      <p className="eyebrow">{firstName ? `Welcome, ${firstName}` : "Welcome"}</p>
      <h1 className="mt-4 font-serif text-4xl sm:text-5xl lg:text-6xl tracking-tight leading-[1.05]">What do you want to send?</h1>
      <p className="mt-4 mb-10 max-w-xl text-base text-muted-foreground leading-relaxed">
        Describe the email in plain words. Soon Studio Mail will draft it from a template for you to edit, approve and send.
      </p>
      {editing || !saved ? (
        <>
          <PromptBox value={text} onChange={setText} onSave={onSave} />
          <SuggestedActions onPick={setText} />
        </>
      ) : (
        <SavedPromptCard saved={saved} onEdit={() => setEditing(true)} onNew={onNew} />
      )}
    </div>
  );
}
