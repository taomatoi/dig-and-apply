# Check claims against the source

For a single line, check that line and return the requested edit. For personal
claims in notes, interview answers, outreach and gap evidence, check the same
facts without requiring a PDF. Keep the actor, task, audience, scope, time,
status, exact units and result tied to the same event. A purpose is not an
observed outcome. Use the full checklist below for a complete resume.

## Sources (the only places facts can come from)
1. The user's **material library** (see `shared/material-library.md`), including confirmed updates.
2. Confirmed facts in chat. Respect storage choices and verify library updates.
3. The user's old resume, for layout and for facts they still stand behind.

Nothing else. If a fact is missing, ask only within the remaining question budget or
leave it out. Keep a "pending, not usable yet" list for things the user is still
building or hasn't confirmed; never use them until confirmed.

## Source check (NON-NEGOTIABLE, before rendering)
Make a table of every line on the resume: summary sentences, each bullet, each skill
group, each tagline part.

| Resume line | Source (library entry, or chat message + date) | OK? |
|---|---|---|

- A line is OK only if every fact, number, tool and claim in it appears in the source.
  Rounding up ("nearly three years" → "three years"), new adjectives that add a claim
  ("fast", "large-scale", "successfully"), and merged results count as new claims.
- Cut or rewrite every line that isn't OK. If the fact matters and budget remains,
  ask the user and record the confirmed answer before using it.
- After rendering, extract the final PDF text with `pdftotext`. With a shell, run
  `python3 -I scripts/check_claims.py resume.txt confirmed-materials.md` on a private
  copy of confirmed facts only. Exclude pending items, examples, negative lists,
  job text and drafts. Review every flag in context before delivery. Without a shell,
  do the same comparisons manually.
- Compare the verb and subject directly with the evidence. “Drafted” cannot become
  “published”, and the team's ticket volume cannot become the candidate's output.
  A career change may highlight transferable methods while retaining the actual
  audience and setting. Never turn students into employees or a class into a client.
- Check each number against its subject, unit, date range and role. Verify qualifiers
  like “nearly,” “+” and “up to,” frequency, ownership, purpose versus outcome and
  draft versus published status. A matching token from another role proves nothing.
  The script covers common English numeric formats and some names. It cannot
  establish meaning, catch every term or replace the source table. For a project
  described as a draft, check its lines against that entry alone. The helper flags
  some unsupported publication verbs, but another project's launch can mask one.
- Keep the table with the job's files. Show the user the rows for new or changed lines
  (the change table's Source column).
*(Lesson from testing: a first draft said "three years" for under three and added
"fast"; only a reread caught it.)*
