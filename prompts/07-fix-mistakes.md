# Fix Mistakes Prompt

**When to use:** When AI files something in the wrong category

**This is the "Fix Button" in action** (Building Block 8 from the book)

---

## The Prompt

```
You filed this entry: "[paste the entry]" under [WRONG CATEGORY].

It should be under [CORRECT CATEGORY].

Please move it and explain why you originally chose [WRONG CATEGORY] so you don't make the same mistake again.
```

---

## Example 1: Idea vs Project Confusion

**What happened:**
AI filed "Podcast about local AI setups" under PROJECTS

**Your fix prompt:**
```
You filed "Podcast about local AI setups" under PROJECTS.

It should be under IDEAS — I'm still thinking about this, I haven't committed to doing it yet.

Please move it and explain why you classified it as a Project.
```

**AI response:**
```
You're right — moved to IDEAS.

I originally classified it as a Project because "podcast" implied a multi-step endeavor (planning, recording, editing, publishing). But you're correct: without commitment to actually do it, it's an Idea.

**Learning for next time:** "Thinking about starting X" = Idea. "Started/Committed to X" = Project.

Updated entry now in IDEAS:

**Idea:** Podcast about local AI setups
**Why It Matters:** People keep asking how to run AI locally
**Potential:** Weekly episodes, interviews, could build audience
**Next Steps (If Any):** Decide by March 1st whether to pursue or archive
**Source:** Conversation with Sarah
**Captured:** 2026-02-22
```

---

## Example 2: People vs Task Confusion

**What happened:**
AI filed "Email Mike about Friday agenda" under PEOPLE

**Your fix prompt:**
```
You filed "Email Mike about Friday agenda" under PEOPLE.

It should be under TASKS — it's an action I need to do, not tracking my relationship with Mike.

Please move it and explain why you put it under People.
```

**AI response:**
```
You're right — moved to TASKS.

I classified it as People because Mike's name appeared. But the capture is about an action ("email Mike"), not about Mike himself or the relationship.

**Learning for next time:** 
- "Email Mike" = TASK (action to do)
- "Mike mentioned he's changing roles" = PEOPLE (context about Mike)

Updated entry now in TASKS:

**Task:** Email Mike about Friday meeting agenda
**Priority:** High
**Due:** 2026-02-25 (needs 2 days notice)
**Context:** Mike organizing meeting, needs my input
**Estimated Time:** 10 minutes
**Status:** Not Started
**Captured:** 2026-02-23
```

---

## Example 3: Task vs Project Confusion

**What happened:**
AI filed "Organize home office" under TASKS

**Your fix prompt:**
```
You filed "Organize home office" under TASKS.

It should be under PROJECTS — this has multiple steps (order lamp, cable management, wall shelves, etc).

Please move it and explain why you thought it was a single task.
```

**AI response:**
```
You're absolutely right — moved to PROJECTS.

I classified it as a Task because "organize" sounded like a single action. But you're correct: multiple distinct steps (ordering items, installation, etc.) = Project.

**Learning for next time:** If it has sub-tasks or will take multiple sessions, it's a Project.

Updated entry now in PROJECTS:

**Project:** Organize Home Office
**Status:** In Progress
**Goal:** Clutter-free workspace with proper lighting and storage
**Deadline:** No deadline
**Next Action:** Order desk lamp and cable organizer
**Notes:** Desk cleared ✅, need: lamp, cables, shelves, budget £200
**Last Updated:** 2026-02-22
```

---

## Why This Prompt Works

1. **You tell the AI it's wrong** (direct feedback)
2. **You tell it the right answer** (correction)
3. **You ask it to explain its reasoning** (so it learns the pattern)

This turns mistakes into learning moments.

---

## Tips for Fixing Mistakes

### Fix Immediately When You Notice

Don't let wrong classifications sit. Fix them as soon as you spot them — this keeps your filing cabinet clean and trains the AI.

### Be Specific About Why

❌ "This is wrong, move it"  
✅ "This is wrong because it's multi-step work, not a single action"

The AI learns better from your reasoning.

### Check the AI's Explanation

If the AI's explanation shows it misunderstood a rule, you might need to clarify your category definitions.

### Don't Overthink Edge Cases

Some things genuinely could go in 2 categories. Just pick one and move on.

---

## Common Mistakes the AI Makes

### 1. Ideas vs Projects
**Mistake:** Classifies thinking about something as commitment to do it

**Fix:** "This is an Idea — I'm thinking about it, not committed yet"

### 2. People vs Tasks
**Mistake:** Classifies "do something for/with a person" as People tracking

**Fix:** "This is a Task — it's an action, not context about the person"

### 3. Tasks vs Projects
**Mistake:** Treats multi-step work as a single task

**Fix:** "This is a Project — it has multiple steps and a goal"

### 4. Ideas vs People
**Mistake:** Classifies "someone mentioned something interesting" as People tracking

**Fix:** "This is an Idea — I'm capturing the concept, not the person"

---

## After Several Fixes

If you're fixing the SAME mistake repeatedly:

**Option 1: Update your templates**

Add a field or example that makes the distinction clearer.

**Option 2: Add a rule to your Drop Box instructions**

In your Claude Project (or wherever you capture), add:
```
Rules for classification:
- "Thinking about X" = Ideas
- "Started X" = Projects
- "Do X for person" = Tasks, not People
```

**Option 3: Use a different AI**

Sometimes ChatGPT classifies differently than Claude. Try the same brain dump in both and see which one "gets you" better.

---

## The Fix Is Fast

Fixing a mistake should take **5 seconds:**

1. Notice it's wrong
2. Paste the fix prompt
3. Read the AI's explanation
4. Move on

**If fixing mistakes feels like work, something's wrong with your system. Simplify.**

---

[← Clarification](./06-clarification.md) | [Next: Custom Category →](./08-custom-category.md)
