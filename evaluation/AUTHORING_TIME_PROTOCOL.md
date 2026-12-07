# Authoring-time measurement (objective O7)

**Objective O7:** reduce authoring effort. Target: the time to get test cases for 10 requirements with the framework is at most 50% of the time to write the same test cases by hand. Measured once, by stopwatch, by one person (the author); the limit is stated in the report. If it is not measured, the report says "not measured" and makes no claim about time saved.

## Procedure (about 90 minutes in total)

1. Take the first 10 requirements of `data/requirements/shop_requirements.md`. Use the same 10 for both parts.
2. **Manual part.** Start a stopwatch. For each requirement write, in a text file or a spreadsheet, test cases in the same form the tool uses: a title, the steps and the expected result, covering a normal case, an invalid-input case and a boundary case. Do not look at the tool's output while you do this. Stop the stopwatch and note the time per requirement.
3. **Framework part.** Run `python -m aitaf analyze` and `generate` on the same 10 requirements (put them in their own file, for example `data/requirements/authoring_10.md`). Start the stopwatch when you start the command and stop it when you have read every generated case and approved or rejected each one (the review is part of the work). Note the time per requirement, including the run time of the commands.
4. Enter the numbers in `evaluation/authoring_time.csv` (one row per requirement, minutes with one decimal). The ratio is the sum of the framework minutes divided by the sum of the manual minutes.
5. Write down the limits next to the result: one person, who is also the author and who knows the shop; the manual cases were written for a demonstration application; the two parts were done in one sitting.

## What to say

- Ratio at most 0.5: "O7 met on one tester: the framework took X% of the manual time."
- Ratio above 0.5: "O7 not met: X% of the manual time." State it as a finding.
- Not measured: "O7 not measured."

Do not estimate the times afterwards; only a stopwatch reading counts.
