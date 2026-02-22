# Build Your AI Second Brain — Companion Materials

**Visual guides, prompts, and templates for complete beginners**

This is the companion repository for **Build Your AI Second Brain** (Deepify Academy Book 3a) by Jake Cusack.

🎯 **If you're completely new to AI and building a second brain — you're in the right place.**

---

## 📚 What's in This Repo

### 🎨 [Visual Guides](./diagrams/)
**Diagrams that show how everything works — no text walls, just visuals:**
- System architecture (how the 8 building blocks fit together)
- Daily workflow (your 2-minute morning routine)
- Weekly workflow (Sunday review in 10 minutes)
- Capture → Sort → File → Nudge process maps
- Decision trees (which tool for what, when to use which category)
- First week timeline (day-by-day visual)

**Formats:** Mermaid (interactive), Excalidraw (hand-drawn style), PNG (ready to print)

### 📝 [Prompts](./prompts/)
**Every AI prompt from the book — copy-paste ready:**
- Brain dump sorting prompt
- Morning briefing prompt
- Weekly review prompt
- Template creation prompts
- Fixing mistakes prompts
- Custom category prompts

**Just copy, paste into Claude/ChatGPT, adapt to your needs.**

### 📋 [Templates](./templates/)
**Ready-to-use templates for your filing cabinet:**
- People template (name, context, follow-ups, notes)
- Projects template (name, status, next action, deadline)
- Ideas template (concept, why it matters, next steps)
- Tasks template (what, when, priority)

**Available as:** Markdown, Google Docs, Notion, Apple Notes

### 📖 [Step-by-Step Guides](./guides/)
**Visual walkthroughs for every chapter:**
- Setting up Claude (screenshots + annotations)
- Creating your first NotebookLM notebook
- Building your filing cabinet (Google Docs, Notion, Apple Notes)
- Your first brain dump → sort → file workflow
- Running your first morning briefing
- Fixing mistakes when AI gets it wrong

### 💡 [Examples](./examples/)
**Real-world examples you can learn from:**
- Example brain dumps (before sorting)
- Example sorted outputs (after AI classification)
- Example morning briefings (actual outputs)
- Example weekly reviews
- Example receipts (audit logs)

---

## 🚀 Quick Start

**Never used GitHub before?** No problem:

1. **Download everything:** Click the green "Code" button → "Download ZIP"
2. **Unzip the folder** on your computer
3. **Open the `diagrams/png/` folder** — start with `00-system-overview.png`
4. **Open the `prompts/` folder** — copy the prompts you need
5. **Follow along with the book** — come back here when you need a visual guide

**Used GitHub before?**
```bash
git clone https://github.com/DeepifyAI/build-your-ai-second-brain.git
cd build-your-ai-second-brain
```

---

## 📐 Diagrams Overview

### Architecture Diagrams (Excalidraw)
- `01-eight-building-blocks.excalidraw` — How the 8 pieces fit together
- `02-data-flow.excalidraw` — Where your thoughts go (capture → storage)
- `03-ai-in-the-middle.excalidraw` — AI as the sorter/organiser (you don't touch filing)

### Process Maps (Mermaid)
- `04-daily-workflow.mmd` — Morning routine (2 minutes)
- `05-weekly-workflow.mmd` — Sunday review (10 minutes)
- `06-capture-to-nudge.mmd` — Full system flow
- `07-when-ai-asks-clarification.mmd` — Bouncer workflow
- `08-fixing-mistakes.mmd` — Fix button workflow

### Decision Trees (Mermaid)
- `09-which-tool.mmd` — Claude vs ChatGPT vs NotebookLM
- `10-which-category.mmd` — People vs Projects vs Ideas vs Tasks
- `11-troubleshooting.mmd` — "Something's wrong" → diagnosis → fix

### Timeline (Mermaid Gantt)
- `12-first-week.mmd` — Day-by-day first week plan

---

## 🎯 How to Use This Repo

**If you're reading the book:**
- Use diagrams as visual companions to each chapter
- Copy prompts when you get to "try this yourself" moments
- Reference templates when setting up your filing cabinet

**If you've finished the book:**
- Keep prompts folder bookmarked (you'll use these daily/weekly)
- Print the quick reference diagram (`00-system-overview.png`)
- Check examples when you're unsure if you're doing it right

**If you're stuck:**
- Look at decision trees (`diagrams/09-which-tool.mmd`, `11-troubleshooting.mmd`)
- Check examples folder for "is mine supposed to look like this?" moments
- Re-read the book's Appendix C (Troubleshooting Guide)

---

## 🛠️ Tools You'll Need

**From the book (all free):**
- [Claude](https://claude.ai) — AI assistant for sorting and briefings
- [Google NotebookLM](https://notebooklm.google.com) — Research tool
- [ChatGPT](https://chat.openai.com) (optional) — Alternative to Claude
- A filing cabinet: [Google Docs](https://docs.google.com), [Apple Notes](https://www.icloud.com/notes), or [Notion](https://notion.so) (free tiers)

**For viewing diagrams (optional):**
- Mermaid diagrams: view on GitHub (they render automatically) or use [Mermaid Live Editor](https://mermaid.live)
- Excalidraw diagrams: [excalidraw.com](https://excalidraw.com) (just drag and drop the .excalidraw files)

**You don't need to install anything.** Everything works in a web browser.

---

## 📊 Visual Guide to the 8 Building Blocks

```
┌─────────────────────────────────────────────────────────────┐
│  YOUR BRAIN                                                 │
│  (thoughts, ideas, tasks, people, everything)               │
└──────────────────┬──────────────────────────────────────────┘
                   │
                   ▼
         ┌─────────────────────┐
         │  1. DROP BOX        │  ◄─── You dump here (5 seconds)
         │  (Claude Project)   │
         └──────────┬──────────┘
                   │
                   ▼
         ┌─────────────────────┐
         │  2. AI SORTER       │  ◄─── AI reads and classifies
         │  (Claude/ChatGPT)   │
         └──────────┬──────────┘
                   │
         ┌─────────┴──────────────────┬─────────────┬──────────┐
         ▼                            ▼             ▼          ▼
    ┌────────┐  ┌──────────┐  ┌─────────┐  ┌─────────┐
    │ PEOPLE │  │ PROJECTS │  │  IDEAS  │  │  TASKS  │
    └────┬───┘  └─────┬────┘  └────┬────┘  └────┬────┘
         │            │            │            │
         └────────────┴────────────┴────────────┘
                      │
                      ▼
         ┌─────────────────────────┐
         │  4. FILING CABINET      │  ◄─── AI files here
         │  (Google Docs / Notion) │       (you rarely touch)
         └──────────┬──────────────┘
                   │
                   ▼
         ┌─────────────────────┐
         │  5. RECEIPT         │  ◄─── Log of what AI did
         └──────────┬──────────┘
                   │
         ┌─────────┴──────────┐
         ▼                    ▼
    ┌──────────┐      ┌─────────────┐
    │ 7. DAILY │      │ 8. WEEKLY   │  ◄─── AI nudges you
    │  NUDGE   │      │   REVIEW    │       (you read, act)
    └──────────┘      └─────────────┘
```

**Full visual diagram:** `diagrams/png/01-eight-building-blocks.png`

---

## 💬 Community & Support

- **Questions about the book?** Join the Deepify Academy community: [skool.com/deepify-2117](https://skool.com/deepify-2117)
- **Found a mistake in the prompts or diagrams?** Open an issue on this repo
- **Built something cool?** Share it! Tag [@jakescusack](https://x.com/jakescusack) on X

---

## 📖 About the Book

**Build Your AI Second Brain** teaches complete beginners how to set up an AI-powered system that remembers everything for you, organises it automatically, and nudges you about what matters each day.

**No coding. No technical skills. Just a browser and 30 minutes of setup.**

- **Book:** Available at [deepify.ai](https://deepify.ai)
- **Author:** Jake Cusack ([@jakescusack](https://x.com/jakescusack))
- **Series:** Deepify Academy Book 3a (101 — Complete Beginner)

**Also in this series:**
- Book 3b (201): Level Up Your AI Second Brain *(coming soon)*
- Book 3c (301): The AI Second Brain Master Class *(coming soon)*
- Book 3d (401): The Autonomous Second Brain *(coming soon)*

---

## 🎓 More from Deepify Academy

- [Build Your Own AI Agent](https://github.com/DeepifyAI/build-your-own-ai-agent) — Voice-enabled AI from scratch
- [Local AI Infrastructure](https://github.com/DeepifyAI/local-ai-infrastructure) — Run LLMs on your own hardware

---

## 📄 License

All prompts, templates, and examples: **Public Domain (CC0)**  
Use them freely. No attribution required.

Diagrams and visual guides: **MIT License**  
Free to use, modify, share. See LICENSE file.

---

**Your brain wasn't built to remember everything. Let AI do it for you.**

Start here: Read the book → Try the prompts → Check the diagrams when you're stuck → Build your second brain in a weekend.

Questions? [skool.com/deepify-2117](https://skool.com/deepify-2117)
