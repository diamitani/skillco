"use client";

import { useState } from "react";
import { Check, Copy } from "@phosphor-icons/react";
import { Button } from "@/components/ui/Button";

/** Every skill ships with a prompt that configures it for the person installing it. */
export function BuildPromptCard({ prompt }: { prompt: string }) {
  const [copied, setCopied] = useState(false);
  return (
    <div className="mb-6 rounded-xl border border-line bg-surface p-4">
      <h2 className="text-base font-bold">Make it yours</h2>
      <p className="mt-1 text-sm text-fg-2">Unzip the skill, then paste this build prompt into your agent. It asks about your use case, rewrites the skill, connects your tools and tests it.</p>
      <Button
        type="button"
        className="mt-3"
        onClick={() => navigator.clipboard.writeText(prompt).then(() => { setCopied(true); setTimeout(() => setCopied(false), 2000); })}
      >
        {copied ? <Check className="h-4 w-4" /> : <Copy className="h-4 w-4" />}
        {copied ? "Copied" : "Copy build prompt"}
      </Button>
      <details className="mt-3">
        <summary className="cursor-pointer text-sm text-fg-2">Read the prompt</summary>
        <pre className="t-mono mt-2 max-h-72 overflow-auto whitespace-pre-wrap rounded-lg bg-navy p-4 text-xs leading-relaxed text-tint">{prompt}</pre>
      </details>
    </div>
  );
}
