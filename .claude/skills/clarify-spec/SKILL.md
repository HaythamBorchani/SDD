---
name: clarify-spec
description: Review a feature's requirements.md for ambiguities, gaps and contradictions before any planning or coding, and record the questions in its Clarifications table. Use before writing or approving plan.md.
---

# Clarify-spec skill

Use this on a feature's `requirements.md` whose status is **draft**.
Your job is to find what is unclear. You do NOT plan or write code, and you do NOT answer your own questions.

## Steps

1. Read `specs/mission.md`, `specs/tech-stack.md` and the feature's `requirements.md`.
2. Go through the checklist below. For every problem found, write one precise question.
3. Prefer questions with a suggested default, e.g.
   "Can duplicate titles exist? (suggested: yes, no uniqueness check)".
4. Ask at most 7 questions, most impactful first. If you find more, list the rest as "minor" in one line each.
5. Add the questions to the "Clarifications" table in `requirements.md` with an empty Answer column.
6. Show the questions to the user and stop. If your agent has a question tool (AskUserQuestion in Claude Code),
   ask them with it instead: the suggested default is the first option, marked "(Recommended)";
   at most 4 questions per call, so 7 questions take two calls. Then continue with step 7.
7. When the user answers: fill in the Answer column. If an answer changes a requirement,
   propose the exact edit to the requirement row and apply it only after the user agrees.
8. When every question has an answer, ask the user whether to set the status to **approved**.

## Checklist

- **IDs:** Does every functional requirement have an `R` ID and every non-functional one an `NF` ID?
- **Testability:** Can each requirement be checked with concrete input and expected output?
  Words like "fast", "user-friendly", "secure", "properly" without a number or rule are red flags.
- **Data:** Are type, required/optional, length/range and default given for every field?
  What happens to `null` versus a missing field?
- **Errors:** Is the status code and body defined for invalid input, not found, conflicts and duplicates?
- **Edge cases:** Empty lists, maximum sizes, whitespace-only strings, unicode, concurrent edits.
- **Scope:** Does anything conflict with `mission.md` principles or its out-of-scope list?
  Does anything overlap a later feature in `roadmap.md`?
- **Non-functional:** Are performance, security, logging and docs expectations stated?
- **Consistency:** Do the stories, data table and requirement rows agree with each other?
