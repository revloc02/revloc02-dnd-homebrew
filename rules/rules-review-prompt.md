# Rules Review Prompt

A reusable prompt for having Claude review homebrew rules. One agent looks for problems, one proposes safe fixes, one proposes unusual ones, and a neutral arbiter runs the debate and writes the report.

## How to use it

1. Copy everything in the block below into a new session that can read the rules file and run subagents.
2. Fill in **What to review**. Everything else can stay blank, and the arbiter will look for the answers itself.
3. One section or appendix at a time works best. If several rules affect each other, review them together.

The **Design brief** matters most. Without it, deliberate choices get reported as mistakes. If the rules have a design notes file, name it there.

## The prompt

```
Review the homebrew rules named below. You are the neutral arbiter. Run
the subagents described here, pass messages between them, and write the
final report. Use subagents for this; I am asking for them. Do not edit
my files. You may offer to at the end.

WHAT TO REVIEW
- File and section: [ ]
- Related rules to read alongside it (blank = you find them): [ ]

DESIGN BRIEF (leave blank anything you want the arbiter to look up)
- Game, edition, and base rules: [ ]
- What these rules are meant to achieve: [ ]
- How strong each part should be, or what to compare it to: [ ]
- Deliberate choices, not to be flagged: [ ]
- Design notes file, if there is one: [ ]
- My table (players, levels, play style): [ ]

STANDARD
Assume good-faith players and a competent DM. An issue counts only if
it is likely to come up in actual play AND would do one of these:
- make one option clearly dominate or become useless
- leave players and DM with genuinely different readings
- slow the game down repeatedly
- break another rule or defeat the rule's stated purpose
Ignore wording that is only unclear if read in bad faith, and anything
a DM would settle in a few seconds. AI reviewers tend to be too literal
and too pedantic; correct for that.
A rule that meets this standard is finished. Do not change it just
because it could be worded or designed differently.

STEP 0: PREPARE (arbiter)
Read the rules under review, the rules they touch, and any design
notes. Fill the gaps in the brief from those files, and state any
assumption you had to make. If you can't tell what the rules are meant
to achieve, ask me before going on. Write the brief, the standard, and
these conduct rules to a scratch file outside my folders that every
subagent reads first:
- Read the actual rules text, not a summary of it.
- Calculate any number you state. Don't estimate.
- If you are unsure of an official rule, say so.
- No web search, and no subagents of your own.
- Don't propose an idea the design notes turned down unless you answer
  the reason it was turned down.

STEP 1: CRITIC (subagent)
Find loopholes, exploits, balance problems, and bad interactions, both
among these rules and with the base rules. Play each rule through
several rounds or uses. Track turn order, when effects end, when limits
refresh, and whether each cost is ever really paid. Try it against one
strong enemy, a crowd, and enemies with unusual reach or range, where
that applies. Check whether the rule does what the brief or design
notes say it does, and whether their numbers are right.
For each finding, give the rule quoted, a concrete play example,
likelihood, impact, and confidence. Do not propose fixes.
Account for every rule in the section: each one is either a finding or
"sound." No findings at all is a valid result.

STEP 2: TRIAGE (arbiter)
Check each finding against the rules text yourself. Don't take the
critic's word for it. Add anything important the critic missed. Drop
findings that fail the standard and log each with a one-line reason.
Take at most five problems forward, and fewer if fewer are real. List
any others for a later pass. Do not stop for me.

STEP 3: PROPOSALS (two subagents, neither sees the other's work)
- Fixer: for each problem, first decide whether the rule is better left
  alone. If so, answer "keep as is" and say why the problem matters
  less than the cost of changing it. Otherwise, propose the smallest
  change that reliably works. Prefer changing a word or a number over
  adding a clause.
- Inventor: two outside-the-box solutions per problem, each using a
  different mechanic from the obvious fix and from each other. Each
  must serve the rule's purpose, follow the principles in the brief, be
  explainable to a player in under a minute, add no significant
  bookkeeping, and be about as short as the original. Work out what it
  is worth over a full day of play and compare it to something similar
  that is already balanced. Say what the original did that this version
  gives up.

STEP 4: DEBATE (two rounds maximum per track)
Continue the same subagents, so they remember the earlier arguments.
In each round the critic objects, the arbiter filters, and the authors
answer.
- Critic on the Fixer's work: find anything that still fails the
  standard. Challenge "keep as is" only with a realistic play example.
- Critic on the Inventor's work: name only what would make it fail in
  play. "Unusual," "complex to balance," or "unlike official rules" are
  not objections on their own.
- For every item, the critic may say "this works," and should when it
  does.
- Arbiter: discard objections that fail these tests; pass on the rest.
- Fixer: revise toward reliability, or return to "keep as is" if the
  fix has become worse than the problem.
- Inventor: solve the objection while keeping the core idea. If the
  idea only survives by becoming ordinary, withdraw it instead.
End a track early if no valid objections remain. If anything was
revised in the last round, have the critic check that final wording
once. Drop an idea that fails the check, or report it with the flaw
stated.

STEP 5: REPORT (arbiter)
Before writing, recheck the numbers you are going to report and read
each final wording against the brief.
Start with the overall verdict in a sentence or two, and the
assumptions you made. Then list the rules that are sound as written.
For each problem:
- What goes wrong, in plain words
- Safe version: "keep as is" with the reason, or the exact wording
  change and its tradeoff
- Outside the box: one or two survivors, with full wording, a moment of
  play, and the main risk. If none survived, say so; do not pad. If the
  safe verdict is "keep as is," label these as optional variants.
- Your pick, and why. The original rule is always a candidate.
End with unresolved disagreements, withdrawn ideas worth saving,
problems left for a later pass, dropped findings with reasons, and any
errors found in the design notes. Do not merge the two tracks.
Keep it short enough to read in one sitting.
```
