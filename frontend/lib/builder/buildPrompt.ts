import source from "@/lib/builder/build-prompt.json";

export const BUILD_PROMPT_FILE = "BUILD_PROMPT.md";

/** The configure-it-for-me prompt every SkillCo skill ships with. Same template as scripts/add-build-prompts.py. */
export function buildPrompt(name: string, description: string) {
  return source.template.replaceAll("{name}", () => name).replaceAll("{description}", () => description || "see SKILL.md.");
}
