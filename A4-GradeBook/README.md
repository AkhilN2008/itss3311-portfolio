# A4 — Student Grade Book Lookup

## What it does

Looks up a name in a Python dictionary and reports the original scores, average, highest score, count above average, and a descending sorted copy. If the name is missing, it offers to add a record by parsing comma-separated integers. This demonstrates record lookup and reporting patterns that also appear in CRMs and business analytics.

All names prefixed with “Demo” and all scores in this public copy are fictional demonstration data. Only those initial records were changed from the original assignment.

## How to run

Requires Python 3; no packages or additional files are needed. From this folder:

```bash
python3 StudentGradeBook.py
```

Enter `Demo Avery` for an existing record. To test adding, run again and enter `Demo Jordan`, then `Y`, then `70, 85, 100`.

## Verified behavior

- Existing record: `[80, 90, 100]`; average `90.00`; highest `100`; one score above average; sorted copy `[100, 90, 80]`.
- Added record: `[70, 85, 100]`; average `85.00`; highest `100`; one score above average; sorted copy `[100, 85, 70]`.
- `sorted()` creates a separate list and leaves the stored score order unchanged.

The program uses exact, case-sensitive name matching. Added records last only for the current run. Numeric-input validation and disk storage are not implemented in this assignment.

## Screenshot

Screenshot of the actual captured Python execution output, displayed in a browser for readability; test inputs are labeled above each run.

![Actual A4 execution showing lookup and adding a fictional record](screenshot.png)

## Career Map discussion

**Prompt: Why does it matter whether a function changes the original data or works on a copy?**

Changing the original data can affect other parts of a program that still need its original order or values. In this grade book, `sorted(scores, reverse=True)` creates a new list, so the stored scores remain in their original sequence. That matters in business analytics because a report may rank transactions while another process still needs their original order for review. Working on a copy makes that reporting step easier to check without changing the underlying records.

## AI and outside-source disclosure

This is Akhil Nalluri's completed course program. ChatGPT assisted with portfolio documentation, the discussion-response draft, execution checks, and screenshot preparation. Career connections and the prompt come from the course Career Map. No replacement program or external software package was added for this portfolio.
