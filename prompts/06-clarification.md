# Clarification Request Prompt

**When to use:** When AI says "low confidence" or can't decide which category something belongs to

**This is the "Bouncer" in action** (Building Block 6 from the book)

---

## The Prompt

```
I captured this note: "[paste your note here]"

The AI wasn't sure where to file it and gave "low confidence."

Based on my second brain system with 4 categories (People, Projects, Ideas, Tasks), where should this go and why?

If it's genuinely ambiguous, give me the options and I'll decide.
```

---

## Example 1: Ambiguous Note

**Your capture:**
```
Conference in March maybe
```

**AI response (low confidence):**
```
I'm not sure if this is:
- A TASK (attend a conference you've been invited to)
- An IDEA (thinking about organizing a conference)
- A PROJECT (if organizing is multi-step)

Could you clarify: Are you attending or organizing? And is this confirmed or just a possibility?
```

**Your clarification:**
```
Attending. It's confirmed — March 15-17 in London.
```

**AI updated response:**
```
Got it! This should be a TASK:

**Task:** Attend AI Conference in London
**Priority:** Medium
**Due:** 2026-03-15 to 2026-03-17
**Context:** Confirmed attendance
**Estimated Time:** 3 days
**Status:** Not Started
**Captured:** 2026-02-23

Filed under TASKS. High confidence now.
```

---

## Example 2: Vague Capture

**Your capture:**
```
Talk to Sarah about the thing
```

**AI response (low confidence):**
```
This is too vague for me to classify confidently. 

Questions:
- What "thing"? (Her move? A project? A favor?)
- Is this capturing something she mentioned, or something you need to do?
- Is "talk to Sarah" the task, or is there a bigger context here?

Could you add more detail?
```

**Your clarification:**
```
She mentioned her dog needs a special vet when she moves to Manchester. I said I'd help find one. Need to text her some recommendations.
```

**AI updated response:**
```
Clear now! This is PEOPLE (since it's about Sarah and helping her):

**Name:** Sarah
**Context:** Friend moving to Manchester, needs vet for dog
**Last Contact:** [when you talked]
**Follow-ups:** 
- Text her vet recommendations in Manchester (her dog needs special care)
**Notes:** Dog's name is Charlie, she's moving mid-March

Filed under PEOPLE. High confidence.
```

---

## Why This Prompt Matters

When AI gives "low confidence," it's not broken — **it's protecting you from mis-filed entries.**

Better to ask than to guess wrong and have you lose trust in the system.

---

## Tips for Clarification

### Be Specific in Your Clarification

❌ Vague: "It's about work"  
✅ Clear: "It's a task I need to do before Friday's team meeting"

❌ Vague: "Something Sarah said"  
✅ Clear: "Sarah asked me to help her find a vet — it's a follow-up I owe her"

### Add Missing Context

If the AI is confused, you probably left out:
- **Who** is involved
- **What** the action is
- **When** it needs to happen (if relevant)
- **Why** you're capturing it

### Sometimes the AI Catches Real Ambiguity

If you can't clearly answer the AI's question, the original note might be too vague for YOU too.

**Example:**
```
AI: "Is this a task or a project?"
You: "Uh... good question. Maybe both?"
```

**→ This means: refine the capture.** What are you actually committing to?

---

## Reducing Clarification Requests

If the AI asks for clarification frequently:

**Cause 1: You're capturing too vaguely**
- Fix: Add one more sentence when you capture
- Instead of: "Conference"
- Try: "Attending AI conference in London, March 15-17"

**Cause 2: Your categories overlap in your mind**
- Fix: Re-read the category descriptions
- Projects = multi-step work
- Tasks = single actions
- Ideas = thinking, not committed
- People = relationships and follow-ups

**Cause 3: You're capturing edge cases**
- Fix: Accept that some things are genuinely ambiguous
- Just pick one and move on (you can always move it later)

---

## What If You Disagree with the AI?

**You're the human. You win.**

If the AI classifies something and you think it's wrong:
1. Use the [Fix Mistakes prompt](./07-fix-mistakes.md)
2. Tell the AI why you disagree
3. The AI learns from the correction

**Example:**
```
You filed "Podcast about local AI" under PROJECTS, but I see it as an IDEA — I haven't committed to doing it yet, just thinking about it.

Please move it to IDEAS.
```

AI will move it and note the distinction for future classifications.

---

[← Create Templates](./04-create-templates.md) | [Next: Fix Mistakes →](./07-fix-mistakes.md)
