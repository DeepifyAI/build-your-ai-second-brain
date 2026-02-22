# Visual Guides — Build Your AI Second Brain

**Diagrams, flowcharts, and visual aids for every concept in the book**

---

## 🎨 What's Here

### Mermaid Diagrams (Interactive)
**Location:** `mermaid/*.mmd`

These are code-based diagrams that render beautifully on GitHub. Click any `.mmd` file to see it rendered.

**How to use:**
- View on GitHub (they auto-render)
- Copy the code into [Mermaid Live Editor](https://mermaid.live) to customize
- Embed in your own notes (Obsidian, Notion, and Markdown apps support Mermaid)

**Diagrams:**
1. **01-daily-workflow.mmd** — Your 2-minute morning routine (flowchart)
2. **02-capture-to-nudge-full-system.mmd** — Complete system flow (comprehensive)
3. **03-which-category-decision-tree.mmd** — "Where does this go?" helper (decision tree)
4. **04-first-week-timeline.mmd** — Day-by-day first week (Gantt timeline)
5. **05-weekly-workflow.mmd** — Sunday review in 10 minutes
6. **06-when-ai-asks-clarification.mmd** — Bouncer workflow (when AI is unsure)
7. **07-fixing-mistakes.mmd** — Fix button workflow
8. **08-which-tool.mmd** — Claude vs ChatGPT vs NotebookLM decision guide
9. **09-troubleshooting.mmd** — "Something's wrong" diagnosis tree

---

### Excalidraw Diagrams (Hand-Drawn Style)
**Location:** `excalidraw/*.excalidraw`

These are visual, hand-drawn style diagrams. More approachable than technical flowcharts.

**How to use:**
- Download the `.excalidraw` file
- Go to [excalidraw.com](https://excalidraw.com)
- Click "Open" → drag your downloaded file
- View, edit, export as PNG

**Diagrams:**
1. **01-eight-building-blocks.excalidraw** — Architecture: how all 8 pieces fit together
2. **02-data-flow.excalidraw** — Where your thoughts go (capture → storage)
3. **03-ai-in-the-middle.excalidraw** — You capture + AI organises = you never touch filing

---

### PNG Exports (Print-Ready)
**Location:** `png/*.png`

Pre-rendered PNG images you can print, save, or embed anywhere. No tools needed.

**Best for:**
- Printing and putting on your wall (start with `00-system-overview.png`)
- Sharing with non-technical friends
- Embedding in your own notes

**Files:**
- `00-system-overview.png` — The full system in one image (print this!)
- All Mermaid diagrams exported as PNGs (for convenience)
- All Excalidraw diagrams exported as PNGs

---

### SVG Exports (High Quality, Scalable)
**Location:** `svg/*.svg`

Vector graphics that scale infinitely without losing quality.

**Best for:**
- Embedding in presentations
- High-resolution printing
- Web use

---

## 📋 How to Use These Diagrams

### If You're Reading the Book

1. **Start with:** `png/00-system-overview.png` — see the big picture
2. **Chapter 2:** `01-eight-building-blocks.excalidraw` — how the pieces fit
3. **Chapter 6-12:** Refer to individual building block diagrams as you build
4. **Chapter 14:** `04-first-week-timeline.mmd` — follow the day-by-day plan
5. **When stuck:** `03-which-category-decision-tree.mmd` or `09-troubleshooting.mmd`

### If You're Already Using Your Second Brain

- **Print:** `00-system-overview.png` — keep it visible for the first month
- **Bookmark:** `03-which-category-decision-tree.mmd` — refer to it when classifying is unclear
- **Daily:** `01-daily-workflow.mmd` — until the routine becomes automatic

### If You're Sharing With Someone

- **Send:** `png/00-system-overview.png` + link to this repo
- **Explain:** "Here's how it works visually" (point to Excalidraw diagrams)
- **Help them start:** Share `04-first-week-timeline.mmd`

---

## 🛠️ Tools for Viewing/Editing

| Format | View On | Edit With | Export To |
|--------|---------|-----------|-----------|
| `.mmd` | GitHub (auto-renders) | [Mermaid Live](https://mermaid.live) | PNG, SVG, PDF |
| `.excalidraw` | [excalidraw.com](https://excalidraw.com) | excalidraw.com | PNG, SVG |
| `.png` | Any image viewer | Any image editor | N/A (already exported) |
| `.svg` | Any modern browser | Inkscape, Figma | PNG, PDF |

---

## 🎓 Understanding the Diagrams

### Color Coding

Most diagrams use consistent colors:
- 🟢 **Green:** You (your actions)
- 🟡 **Yellow:** Capture/Input (drop box, brain dumps)
- 🔵 **Blue:** AI Processing (sorting, classifying)
- 🟣 **Purple:** Storage (filing cabinet)
- 🔴 **Red:** Output/Nudges (briefings, reviews)

### Symbol Legend

- **Rectangle:** A step or component
- **Diamond:** A decision point (choose a path)
- **Arrow:** Flow direction
- **Dashed arrow:** Happens later / async
- **Thick border:** You interact here
- **Thin border:** AI handles this

---

## 📐 Creating Your Own Diagrams

Found these helpful? Make your own!

**For process flows (Mermaid):**
```mermaid
graph TD
    A[Start] --> B{Decision?}
    B -->|Yes| C[Do this]
    B -->|No| D[Do that]
```

**For architecture (Excalidraw):**
- Go to excalidraw.com
- Use rectangles for components
- Use arrows for connections
- Use hand-drawn style (roughness slider)

**For timelines (Mermaid Gantt):**
```mermaid
gantt
    title My Week
    Day 1 : done, 2026-02-24, 1d
    Day 2 : active, 2026-02-25, 1d
```

---

## 💡 Tips for Visual Learners

If you're someone who learns best with visuals:

1. **Print the PNGs** — physical reference beats digital for many people
2. **Annotate them** — print and write notes/questions directly on the diagrams
3. **Create your own** — sketch the system in your own words using these as templates
4. **Use color** — when printing, use color printer or hand-color the categories
5. **Put them where you'll see them** — near your desk for the first 2-4 weeks

---

## 🚀 Quick Links

- **Start here:** [System Overview PNG](./png/00-system-overview.png)
- **Understand the flow:** [Capture to Nudge](./mermaid/02-capture-to-nudge-full-system.mmd)
- **First week plan:** [Timeline](./mermaid/04-first-week-timeline.mmd)
- **When stuck:** [Decision Tree](./mermaid/03-which-category-decision-tree.mmd)

---

**Visual guides make complex systems simple. Start with the overview, zoom in as needed.**

[← Back to Main Repo](../README.md)
