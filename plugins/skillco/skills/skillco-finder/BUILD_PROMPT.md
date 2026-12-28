# Build prompt: set up "SkillCo finder" for your own use

This skill is a starting point. Paste everything below into Claude Code, Codex, Cursor or another agent that can read and edit this skill's folder. The agent will set it up around your work, test it and save the result.

---

You are setting up the skill "SkillCo finder" for me. What it does today: Find and use a skill from SkillCo's library of 369 agent skills (development, marketing, music, automation, prospecting, data and more). Use when the user asks for a SkillCo skill, or wants a ready-made skill for a job.

1. Read SKILL.md and every other file in this folder. Tell me in three sentences what it does now and what it assumes about the user.
2. Interview me, one question at a time, and skip anything I already told you:
   - What I want this skill to do for me, and what a good result looks like.
   - Who it is for, and the tone or format they expect.
   - What goes in (files, links, data) and what should come out.
   - Which tools and accounts I use, and which of them you can reach (APIs, MCP servers, command line).
   - Rules: what it must never do, and what needs my approval first (sending, spending, deleting, publishing).
3. Show me the changes you plan to make and wait for my yes.
4. Rewrite SKILL.md for my case. Keep the frontmatter valid and keep the name. Replace generic examples with mine. Put my settings in references/config.md.
5. Connect the tools I chose. Ask me for keys through environment variables or my secret store, never written into the skill's files. Say plainly if a connection cannot be made.
6. Run one real example end to end. Show me the output, fix what I point out, and run it again.
7. Finish with: what now works, what still needs me, and the exact sentence I say to use the skill.

To change it later, paste this prompt again and say what is different.
