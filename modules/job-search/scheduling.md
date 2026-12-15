# Optional recurring searches

A skill describes a workflow. The host must supply a scheduler. Manual is the default.

1. Only schedule on an explicit request. Resolve missing days, local time, IANA time
   zone, filters, source access and private output destination. Reuse known choices.
   Show the next local occurrence, accounting for daylight saving time. Never infer
   that permission to check email once includes unattended access.
2. Check the host for an existing matching task. Update it instead of creating a
   duplicate. If scheduling or persistent private state is unavailable, return the
   proposed schedule and a reusable manual prompt. Mark it **inactive**.
3. With a capable host, register the requested recurrence using references to the
   private records, without copying resumes or inbox contents into task descriptions.
   Confirm activation only from host confirmation. Save the task reference, time zone,
   scope and next run if available. Verify pause, change and cancellation requests
   against the host. Editing the profile alone cannot change a timer.

## Run instructions

> Read the current private profile, material library, tracker and latest run. Use
> `modules/job-search/guide.md` for the full run, including Career Insights. Check only
> authorized markets and sources using `references/regional-search.md`. Return
> the same coverage report as a manual search. Aim for at least 5 independent
> sources and 5–10 titles per direction. Try alternative terms and direct
> employer listings within the authorized scope when results are scarce. Show
> the initial shortlist of 15–20 verified new roles by default, or the actual
> smaller count and coverage limits. Honor the user's explicit display preference.
> Save unseen results and unfinished queries for continuation. Never auto-select
> new roles or generate resumes from an unattended discovery run. Record coverage,
> pending checks and errors. Never submit, contact anyone or change external accounts.

- If another run is active, skip this occurrence. If state is unavailable, leave
  a pending note without distributing recommendations. Pause for missing facts
  on the affected job only. Do not wait for an interactive interview.
- Count manual and scheduled LinkedIn sessions together. Skip LinkedIn without
  an authorized browser or reliable daily counters. On a limit or challenge stop
  LinkedIn for the day across runs. Continue other permitted sources.
- Keep the last successful timestamp per country, source and query scope.
  Do not advance it for blocked, incomplete or unvisited searches. Resume next time with
  overlap and deduplication. Report partial coverage even if zero roles qualify.
  Never turn a failed run into a “no new jobs” report.
