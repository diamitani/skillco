"use client";

import { useState, type ReactNode } from "react";
import { FileViewer } from "@/components/dashboard/FileViewer";
import { SegmentedControl } from "@/components/planes/SegmentedControl";

const TABS = [
  { id: "readme", label: "README" },
  { id: "install", label: "Install" },
  { id: "files", label: "Files" },
] as const;

export function SkillTabs({ readme, files, install }: { readme: string; files: Record<string, string>; install: ReactNode }) {
  const [tab, setTab] = useState<(typeof TABS)[number]["id"]>("readme");
  return (
    <div>
      <SegmentedControl
        id="skill-tabs"
        compact={false}
        className="w-full sm:w-96 max-w-full"
        options={TABS.map((t) => ({ label: t.label, value: t.id }))}
        value={tab}
        onChange={(v: string) => {
          const next = TABS.find((t) => t.id === v);
          if (next) setTab(next.id);
        }}
      />
      <div className="mt-6">
        {tab === "readme" && (
          <article className="rounded-xl border border-line bg-surface p-6">
            <pre className="whitespace-pre-wrap font-sans text-sm leading-relaxed text-fg-2">{readme}</pre>
          </article>
        )}
        {tab === "install" && install}
        {tab === "files" && (Object.keys(files).length ? <FileViewer files={files} /> : <p className="text-sm text-fg-3">Files are inside the zip download.</p>)}
      </div>
    </div>
  );
}
