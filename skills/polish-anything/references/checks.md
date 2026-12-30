# Checks by domain

Select checks that match the deliverable. If the work spans formats, check each transfer.
For example, a correction in a workbook must reach the chart in the final presentation.

## Original design

For a custom design, sketch a similar brief for a different client. Which choices survive a change of name?
Keep familiar controls and required brand conventions. Rework interchangeable features that should express the client's specific needs.
If a reference dominates the draft, describe one useful relationship. Close the reference and rebuild that relationship with the user's material.
For a cluttered draft, try one pass with only spacing, scale, position, and removal. Preserve required content.

## Handoffs

Read the instructions as a recipient who cannot contact the author.
Identify guesses that would change the next action. Explain how each answer changes the plan.
For example, offline reading and offline editing require different recovery steps.
Resolve these gaps from evidence before asking the user.

## Code and command-line tools

Use the final package or release build in a clean temporary directory. Follow the user instructions to complete a real task.
Check the output, exit status, and side effects. Try empty input, invalid input, or a retry after interruption.
Check that existing data remains usable. If you tested only the source, report that the package remains untested.
For a regression, hold the test fixed in an isolated copy. Remove only your fix and reproduce the original failure.
Restore the fix. Check that the test passes. An unrelated build failure cannot prove the test detects the defect.

## Architecture and dependency reports

Identify the target version, build configuration, and limits of the available inventory.
Define arrow direction. For example, `Client → Core → Base` means Client depends on Core and Core depends on Base.
Identify downstream consumers and upstream dependencies relative to the target.

Check build dependencies against manifests or build targets. Trace runtime calls separately.
Distinguish direct, transitive, optional, and test dependencies. Check platform conditions and feature flags.
A declared dependency alone cannot prove that a specific execution path uses it.
Trace a representative path from the entry point to its effect. Cite file locations or trace records.
For a proposed replacement, check the affected contracts and identify callers that need another test.

## Performance

Keep hardware, inputs, precision, warmup, and timing boundaries constant. Check that results agree before you repeat measurements.
Inspect variation and tail latency under the user's workload. Use a profiler to locate the bottleneck.
Repeat the measurements on the target build under a representative load. Limit claims to the environment you tested.
Before reporting a success rate, compare recorded outcomes with independent counts of attempts over the same period.
Check for silent omissions such as timeouts before logging starts. If the denominator remains unknown, report counts and the gap.

## Websites and user interfaces

Open the final build in the target browser. Complete the main task from the normal entry point. Refresh the page.
Check small screens, long text, empty states, error recovery, and keyboard controls.
Inspect visual hierarchy, spacing, and feedback at the intended screen size. Compare matching states when a reference exists.
Magnify text edges, alignment, and spacing. Inspect focus, loading, and recovery states in the running interface.
Check that the original content and actions still work after visual changes.
Screenshots show layout. Test interactions directly to check behavior.
Hide the previous screen. Can the user identify the item, amount, and consequence at the decision point?
Repeat a frequent action. Would an effect that helps on first use obstruct the hundredth attempt?
Check the visible result of the action even if the network appears idle.

## Presentations and PDFs

Read the material in presentation order. Check conclusions and chart values. Render every page of the final file.
Review thumbnails for pacing. At presentation size, check for clipping, font substitutions, overlaps, and contrast problems.
Open each requested format. Check that each export contains the corrections.

## Research and writing

Check the source, date, and scope of key claims against primary material. Independently check denominators, units, and changes in value.
Seek evidence that could contradict the conclusion. Read the final text from the recipient's perspective.
Check decision criteria, tone, and uncertainty. Preserve the distinction between a possibility and a commitment.
Check that relative dates such as “tonight” still make sense when the recipient reads the text.

## Spreadsheets

Change a key input in a copy. Trace the effect on formulas, totals, and charts.
Use an independent calculation to check boundary rows, blank cells, and references across sheets.
Restore the intended inputs. Recalculate the workbook in the target application. Save the final file. Reopen it.
Distinguish cached values from results that the formulas produce.

## Animation and video

Play the entire final encode. Check pacing, audio synchronization, and the first and last frames.
Inspect rapid motion, contact points, transitions, and subtitle changes frame by frame.
Check resolution, frame rate, duration, and audio tracks. Still frames cannot establish smooth motion or audio synchronization.

## AI skills

Test automatic selection with natural requests and similar requests outside the scope.
In separate fresh sessions, compare the same task with and without the skill.
Inspect the transcript, tool calls, and actual output. Report skill discovery, model selection, and task completion separately.
Prohibit further delegation when you test the subagent that conducts the independent review.
