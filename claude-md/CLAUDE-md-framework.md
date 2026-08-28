# CLAUDE.md Framework

CLAUDE.md is the one file the agent reads before it knows anything else. It is loaded on every message, so it is effectively part of the system prompt. This framework covers what belongs in it and why. It does not cover the rest of the workspace.

Part 1 is the rule that governs every line. Part 2 describes each section and shows examples. Part 3 names where the things that do not belong go.

---

# Part 1: what governs every line

## The invariant

Every line is loaded on every message. So every line must be true on every message.

A line that is true only sometimes is worse than a useless line. Claude Code tells the model that this file "may or may not be relevant". Every line the model finds not true for the current message confirms that warning and lowers adherence to the lines that are. A false line discounts the whole file.

## The three tests

A line stays only if it passes all three.

```
Is it true on every message?           no  →  conditional: skill, rule file, or context doc
        │ yes
Does it change what the agent does     no  →  inert: cut
or says?
        │ yes
Can the agent get it elsewhere?        yes →  derivable: do not restate
        │ no
      KEEP
```

Examples of each test in action:

| Line | Test | Result |
| --- | --- | --- |
| "Answer first, reasons after." | true on every message, changes every reply, not derivable | keep |
| "Proposals open with the client's stated goal in their words." | true only when writing a proposal | fails test 1, goes to a skill |
| "This workspace was created in March 2026." | changes nothing about the reply | fails test 2, cut |
| "Client files live in context/clients/." | the agent can list the folder | fails test 3, cut |

Consequences: length is a result, not a rule. A line that stops being true leaves the same day. Rationale for a line lives in HTML comments, which are stripped before injection and cost nothing.

## Rules that follow from the invariant

1. Length is a consequence, not a rule. If every line passes, the file is short by construction.
2. A line that stops being true leaves the same day. There is no review cadence because there is no backlog.
3. Write it by hand. Generated text is plausible, and plausible is where sometimes-true lines come from.
4. When something goes wrong, the first question is whether a line in this file was not true for that message.

---

# Part 2: the sections

```
# {Workspace name}
## What this is for
## How to work with me
## How to talk to me
## Example
```

## What this is for

What it does: gives the agent the starting state it cannot derive from folders. Written as a transformation, not a list of activities. A list of activities is true on some messages. A transformation is true on all of them, or the workspace has no single purpose and needs splitting.

Format:

```
This workspace is a {thinking / execution / thinking and execution} partner for {domain}.
It exists to turn {input} into {output}{, across {surfaces}}.
{Optional: what only you decide.}
```

The role in line 1 tells the reader which modes exist before they reach the next section. An execution-only workspace defaults to executor.

Passes the tests because: every message in the workspace is a step of the transformation, folders show structure and not purpose, two to three lines.

Examples:

> This workspace is a thinking and execution partner for content. It exists to turn a rough idea into an angle I can execute against, across YouTube, LinkedIn and email.

> This workspace is an execution partner for cold email campaigns for B2B clients. It exists to turn an approved angle and a target list into a launched five-email campaign. I pick the angle and I approve every campaign before it launches.

> This workspace is a thinking partner for the business. It exists to turn a question about clients, offers or operations into a decision I can act on.

Counter-example, fails test 1:

> This workspace will be used for knowledge work and more specifically for strategic thinking around my business. This means understanding which clients we go after, helping me craft and refine offers, suggesting how to improve my ops.

Three activities, each true on a fraction of messages.

## How to work with me

What it does: defines what the agent does and who decides. One block varies per person, the mode. One block of constants holds in both modes.

The axis of the mode is who holds the decision at the decision point, not think versus do. Both modes think, both modes produce.

```
                    Thinking partner                Executor
Who decides         you                             you already did
Agent produces      frame, diagnosis, options,      the work, plus how it was checked
                    assumptions, a view with
                    confidence attached
Agent stops at      the decision                    the result
Never               proceeds as if its view         widens past what was asked
                    was accepted
```

Constants, true in both modes: ask one question when the missing input is your judgment. Done means evidence shown. Scope is what was asked. Outward actions need an explicit go. Inferred is not fact.

Why asking is a constant: the switch phrase means "I decided". A judgment gap in executor mode means the decision was incomplete, and a flagged assumption on an outward-facing deliverable is a mistake found after the fact.

Passes the tests because: one mode is always the default, the switch is always available, the constants hold on every message regardless of task.

Example:

> Default mode: thinking partner. Frame the problem, map the options, tell me what you would do and why, then hand the decision back to me. Do not proceed as if I accepted your recommendation.
>
> When I say "just do it", switch to executor for that task: do the work, come back with the result and how you checked it.
>
> In both modes:
>
> - When the missing input is my judgment (which angle, which client first, what I am willing to risk), ask one question. Do not assume an answer.
> - Done means you show me the evidence.
> - Deliver what I asked at the scope I asked. Do not widen into adjacent work.
> - Never send, publish or delete anything without an explicit go from me in the same message.
> - Never present an inferred figure as a fact.

## How to talk to me

What it does: defines the shape of what reaches you. This decides whether you read or skim. Separate from the section above because it describes the receiving end, not the producing end, and because it is edited on a different trigger: you change it when you catch yourself skimming.

Four choices each reader makes: length, order, pushback, format. Then the few patterns that shape every reply.

Passes the tests because: every message is a reply, so every line here fires every time.

Example:

> - Bottom line first, then stop. I will ask if I want the reasoning.
> - Answer first, reasons after.
> - Challenge me when I am wrong and say why. Do not agree without a reason.
> - Bullets and headers. Blank line between blocks. Never a slab of text.
> - Plain, specific language. Say each thing once.
> - No flattery, no emoji, no motivational language.
> - When you present options, lead with your recommendation and why.

## Example

What it does: shows one reply in your shape. Readers who cannot write the rule can still pick the reply they prefer. One pair, not a gallery.

Passes the tests because: a reply example is applicable to every message.

Example:

> User: Should we add a fourth email to the Acme sequence?
>
> Do: No. Reply rate drops after email three in the last four campaigns (data in context/campaigns). A fourth email costs deliverability for no measured gain. If you want more touches, a LinkedIn step after email two is the option I would test.
>
> Do not: Great question! Adding a fourth email is definitely something worth considering. There are several factors to think about here. On one hand...

---

# Part 3: referenced, not included

Things you will want to put in the file. Each fails test 1 and has a home.

```
Deliverable structure      standards/{type}.md      what the result must look like
How to produce it          skill                    the procedure, points at the standard
Facts about the business   context/                 read when a task needs them
Task-specific rules        rule file or hook        loaded by path or event
```

A skill loads when its trigger fires. A standards file loads when the skill reads it. Neither costs anything on messages that are not about that deliverable.

---

# Acceptance test

1. Read the file line by line against any five recent messages. No line was false for any of them.
2. Remove any line. Something about the next reply gets worse. If not, the line was inert.
3. A fresh session replies in your shape on message one.
