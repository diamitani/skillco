#!/usr/bin/env python3
"""Build the SkillCo plugin (Claude Code and Codex) from the published skill zips.

Also fixes any zip whose skill name breaks the upload rules (over 64
characters, or using a reserved word). Run from the repo root."""
import io, json, os, re, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOWNLOADS = os.path.join(ROOT, "frontend/public/downloads")
CATALOG = open(os.path.join(ROOT, "frontend/lib/skills.ts"), encoding="utf-8").read()
PLUGIN = os.path.join(ROOT, "plugins/skillco")

def safe(name, slug):
    if len(name) <= 64 and not re.search("claude|anthropic", name):
        return name
    half = slug[: len(slug) // 2]
    short = re.sub("claude|anthropic", "ai", half if slug == f"{half}-{half}" else slug)
    short = re.sub(r"-skill-|-{2,}", "-", short)
    words = short.split("-")
    if len(words) % 2 == 0 and words[: len(words) // 2] == words[len(words) // 2 :]:
        words = words[: len(words) // 2]
    return "-".join(words)[:64].strip("-")

def fix_zip(path, slug):
    with zipfile.ZipFile(path) as z:
        entries = [(i.filename, z.read(i)) for i in z.infolist() if not i.is_dir()]
    skill = min((n for n, _ in entries if n.endswith("SKILL.md")), key=len)
    text = dict(entries)[skill].decode("utf-8")
    found = re.search(r"^name:\s*[\"']?([^\"'\n]+)", text, re.M)
    name = found.group(1).strip()
    fixed = safe(name, slug)
    if fixed == name:
        return False
    folder = skill.rsplit("/", 1)[0] + "/"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for n, data in entries:
            if n == skill:
                data = (text[: found.start()] + f"name: {fixed}" + text[text.index("\n", found.start()) :]).encode()
            z.writestr(f"{fixed}/{n[len(folder):]}" if n.startswith(folder) else n, data)
    return True

ids = re.findall(r'"?id"?:\s*"([a-z0-9-]+)",\s*"?name"?:', CATALOG)
rows, fixed = [], []
for slug in sorted(set(ids)):
    path = os.path.join(DOWNLOADS, f"{slug}.zip")
    if not os.path.exists(path):
        continue
    if fix_zip(path, slug):
        fixed.append(slug)
    block = CATALOG[CATALOG.index(f'"{slug}"') :][:600]
    desc = re.search(r'"?description"?:\s*("(?:\\.|[^"\\])*")', block)
    desc = " ".join(json.loads(desc.group(1)).split()) if desc else ""
    desc = re.sub(r"[<>|]", "", desc)
    desc = re.sub(r"^LLM-agnostic .*? skill that instructs any AI model \([^)]*\) to ", "", desc)
    rows.append(f"- `{slug}`: {desc[:110]}")

skill = f"""---
name: skillco-finder
description: "Find and use a skill from SkillCo's library of {len(rows)} agent skills (development, marketing, music, automation, prospecting, data and more). Use when the user asks for a SkillCo skill, or wants a ready-made skill for a job."
---
# SkillCo finder

1. Search `references/index.md` for the job (one line per skill: id and what it does). Offer the best one to three matches.
2. After the user picks one, download `https://skillco.work/downloads/<id>.zip`.
3. Unzip it and show the user what is inside before using it. Read any scripts first and do not run them without the user's approval.
4. Follow that skill's SKILL.md for the task. Ask before anything is sent, changed or paid for.

Community skills come with no warranty. Review each one before relying on it.
"""
def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)

about = f"{len(rows)} agent skills from skillco.work, found and loaded on demand."
base = {"name": "skillco", "version": "1.0.0", "description": about, "author": {"name": "SkillCo", "url": "https://skillco.work"}, "homepage": "https://skillco.work", "keywords": ["skills", "agents", "claude", "codex", "library"]}
write("plugins/skillco/.claude-plugin/plugin.json", json.dumps(base, indent=2) + "\n")
write("plugins/skillco/.codex-plugin/plugin.json", json.dumps({**base, "skills": "./skills/"}, indent=2) + "\n")
write("plugins/skillco/skills/skillco-finder/SKILL.md", skill)
write("plugins/skillco/skills/skillco-finder/references/index.md", "# SkillCo index\n\n" + "\n".join(rows) + "\n")
write("plugins/skillco/README.md", f"# SkillCo plugin\n\n{about}\n\n## Claude Code\n\n    /plugin marketplace add diamitani/skillco\n    /plugin install skillco@skillco\n\n## Codex\n\n    codex plugin marketplace add diamitani/skillco\n    codex plugin add skillco@skillco\n")
write(".claude-plugin/marketplace.json", json.dumps({"name": "skillco", "description": about, "owner": {"name": "SkillCo"}, "plugins": [{"name": "skillco", "source": "./plugins/skillco", "description": about, "keywords": base["keywords"]}]}, indent=2) + "\n")
write(".agents/plugins/marketplace.json", json.dumps({"name": "skillco", "interface": {"displayName": "SkillCo"}, "plugins": [{"name": "skillco", "source": {"source": "local", "path": "./plugins/skillco"}, "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}, "category": "Productivity"}]}, indent=2) + "\n")
print("indexed", len(rows), "fixed", fixed)
