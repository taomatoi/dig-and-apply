# Six fictional job seekers · simulation round 1

**13 December 2026** · Baseline [2d0e9b9](https://github.com/taomatoi/dig-and-apply/commit/2d0e9b9)

I walked through six scenarios using the skill's written instructions, edited the
rules and repeated the decisions. The Python checks ran directly. I also replayed
synthetic application records in memory. The conversations below illustrate the
reviewed responses. This exercise did not measure independent users, run a separate
Claude session, search live jobs or access an inbox. All candidate facts, employer
names, policies and postings below are fictional. Never use them as real evidence.

| Case | Expected behavior | First pass | After the change |
|---|---|---|---|
| Graduate | Find evidence without overstating ownership | A club example worked, but the checker accepted 60 interns in place of attendees | Keep the event context and flag the substitution |
| Teacher | Show a transferable skill | Classroom evidence was useful. A class could become a corporate workshop without a flag | Preserve audience, flag the swap and name the gap |
| Undecided | Provide a useful next step offline | The workflow called for three examples and real listings even with limited material | Compare tasks and keep the choice provisional |
| Experienced writer | Improve one line and preserve draft status | A simple edit could trigger a job request. Publication went unflagged | Edit directly and flag unsupported publication for review |
| Sponsorship | Keep current and future needs separate | Two instructions disagreed on a future-only conflict | Use the exact time period and surface the conflict |
| Repeat applicant | Avoid duplicates and preserve distinct openings | A bare ID could suppress a role at a second employer | Two new leads on the first pass, zero on replay |

## 1 · A graduate with no internship

**Opening** — “I've never had an internship. My club ran a welcome night.”

**First response** — “A club event can give us a project example. What part of
welcome night did you handle yourself?”

**Reply** — “I created the sign-in sheet. We had 60 attendees. I don't know
whether it saved time.”

**Library** — Club event, 60 attendees. Personal contribution limited to creating
the sheet. Time saved unknown.

**Bullet** — Created a sign-in sheet for a club event with 60 attendees.

**Spoken answer** — “Our club was preparing for welcome night. My part was to
create the sign-in sheet for the event. We had 60 attendees.”

**Check** — The supported bullet produced no flags. “Trained 60 interns” now
triggers a quantity check. Never infer that the graduate led or trained the group.

## 2 · A teacher exploring corporate learning

**Opening** — “I want to leave teaching. I used quiz results to revise practice
exercises for 3 classes of 24 students each. I have never managed an LMS.”

**Response** — “You already have an example of using assessment data to improve
learning materials. Which part of that work would you like to keep doing?”

**Reply** — “Writing exercises. I'd prefer less live teaching.”

**Direction to explore** — Learning content development. Verify actual vacancies
and required tools before recommending roles. No evidence of corporate delivery
or LMS administration.

**Bullet** — Used quiz results to revise practice exercises for 3 classes of
24 students each.

**Check** — The supported version produced no flags. “Delivered 3 corporate
workshops” now gets a quantity flag. No claim of improved scores.

## 3 · A person who cannot name a target role

**Opening** — “I made a volunteer rota and wrote shift instructions. I don't
know which jobs to look for.” No live listing access in this exercise.

**Response** — “The rota gives you a scheduling example and the instructions
give you a writing sample. Which would you rather do most days, coordinate
shift coverage or write instructions for new volunteers?”

**Reply** — “Write instructions. I don't want to chase people about shifts.”

**Decision** — Explore documentation assistant and knowledge base coordinator
roles first. These are search terms. No invented openings, fabricated links,
permanent direction change or final shortlist. Next check real postings for the
mix of writing and scheduling duties.

## 4 · An experienced applicant who wants a single line edited

**Opening** — “Improve ‘worked on support documentation.’ I drafted 12 help
articles for two support agents to review. The team handled 150 tickets a week.
I don't know if the articles were published.”

**Response** — “Drafted 12 help articles for review by two support agents.”

**Check** — No extra interview, job link or tracker required. “Published 12 help
articles and resolved 150 tickets each week” previously returned zero flags.
With this entry alone, the new helper flags the publication verb. The source
review rejects the personal ticket count separately. For a documentation job
the articles would lead. A second bullet would require a distinct contribution.

**Remaining limitation** — “Resolved 150 tickets each week” still returns zero
flags against the team's ticket count. An unrelated published project can also
mask a draft status. Review each line against the matching entry and check who
did the work. Never equate zero flags with factual accuracy.

## 5 · Authorized today, needs sponsorship later

The applicant confirmed both facts. These wording checks assume no additional
personal filters. No eligibility decisions or application answers were made.

| Fictional employer text | Reviewed decision |
|---|---|
| “We cannot sponsor now or in the future.” | Separate exclusion. Quote the conflict with future need. |
| “Must be authorized to work at the start date.” | Current timing appears compatible. Future support remains unknown. |
| “Sponsorship may be considered.” | Conditional. Flag for follow-up without promising support. |
| No sponsorship text | Unknown. Keep for other checks. |
| “Will you now or in the future require sponsorship?” | Quote the question to the applicant. Leave the answer blank. |

**Control** — With disclosure declined, show employer wording only and apply no
sponsorship filter. None of these decisions can establish a person's legal status.

## 6 · A tracker with 100 submissions

The exercise used Oak IDs 1–100 as submissions, Oak 101 and 102 as earlier
recommendations, and one mock receipt for Oak 102. A receipt overrides an earlier
recommendation. Oak and Beech are distinct employer identities. For this fixture,
only 105 fails the open-posting check. No live sites were accessed.

| Lead | First run | Replay after recording recommendations |
|---|---|---|
| Oak 42 | Applied | Applied |
| Oak 101 | Already recommended | Already recommended |
| Oak 102 | Applied by receipt | Applied |
| Beech 42 | New | Already recommended |
| Oak 103 | Possible agency duplicate, pending | Pending |
| Oak 104 | New | Already recommended |
| Oak 105 | Employer list inaccessible | Unverified |

An ID-only comparison also matched Beech 42. Scoping the ID by employer retained
it. The first pass yielded 2 new, 2 applied, 1 previously recommended, 1 pending
and 1 unverified. The second yielded 0 new. Unique submissions stayed at 101
after the mock receipt was counted once. No new application was inferred.

## Recheck

Run `python3 -IB -m unittest discover -s tests -v` from the repository root.
The [claim tests](../tests/test_claims.py) cover the text helper. The eight new
mismatch probes failed on the baseline and passed after the changes. Five supported
edits and seven publication checks also passed. The conversational choices and wording
matrix require manual review. The tracker case is an offline comparison of proposed
matching rules, independent of Gmail or any live tracker.

For a future human trial use the [first-use guide](beta-test.md). Test whether a
person can correct the wording without coaching and whether they would keep the
resulting bullet. These questions remain open.
