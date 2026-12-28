#!/usr/bin/env python3
"""Put BUILD_PROMPT.md next to every SKILL.md in the published zips and the plugin. Safe to re-run."""
import glob, json, os, re, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = json.load(open(os.path.join(ROOT, "frontend/lib/builder/build-prompt.json")))["template"]

def prompt(text, folder):
    front = re.match(r"^---\n(.*?)\n---", text, re.S)
    front = front.group(1) if front else ""
    def field(key):
        m = re.search(rf"^{key}:[ \t]*(.*(?:\n[ \t]+.*)*)", front, re.M)
        value = " ".join(m.group(1).split()) if m else ""
        return re.sub(r"^[>|]-?\s*", "", value).strip("\"' ")
    heading = re.search(r"^# (.+)$", text, re.M)
    name = (heading.group(1).strip() if heading else "") or field("name") or folder
    return TEMPLATE.replace("{name}", name).replace("{description}", field("description") or "see SKILL.md.")

done = skills = 0
for path in sorted(glob.glob(os.path.join(ROOT, "frontend/public/downloads/*.zip"))):
    with zipfile.ZipFile(path) as z:
        entries = [(i, z.read(i)) for i in z.infolist()]
    names = {i.filename for i, _ in entries}
    add = []
    for info, data in entries:
        if os.path.basename(info.filename) != "SKILL.md":
            continue
        folder = os.path.dirname(info.filename)
        target = os.path.join(folder, "BUILD_PROMPT.md")
        if target in names:
            continue
        new = zipfile.ZipInfo(target, date_time=info.date_time)
        new.compress_type = zipfile.ZIP_DEFLATED
        new.external_attr = 0o644 << 16
        add.append((new, prompt(data.decode("utf-8", "replace"), folder or os.path.basename(path)[:-4])))
    if add:
        with zipfile.ZipFile(path, "a") as z:
            for info, text in add:
                z.writestr(info, text)
        done += 1
        skills += len(add)
for path in glob.glob(os.path.join(ROOT, "plugins/**/SKILL.md"), recursive=True):
    target = os.path.join(os.path.dirname(path), "BUILD_PROMPT.md")
    if not os.path.exists(target):
        open(target, "w").write(prompt(open(path, encoding="utf-8").read(), os.path.basename(os.path.dirname(path))))
        skills += 1
print(f"{done} zips updated, {skills} build prompts added")
