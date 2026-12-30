# Checks by domain

Select checks that match the deliverable. If the work spans formats, check each transfer.
For example, a correction in a workbook must reach the chart in the final presentation.

## Code and command-line tools

Use the final package or release build in a clean temporary directory. Follow the user instructions to complete a real task.
Check the output, exit status, and side effects. Try empty input, invalid input, or a retry after interruption.
Check that existing data remains usable. If you tested only the source, report that the package remains untested.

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

## Websites and user interfaces

Open the final build in the target browser. Complete the main task from the normal entry point. Refresh the page.
Check small screens, long text, empty states, error recovery, and keyboard controls.
Inspect visual hierarchy, spacing, and feedback at the intended screen size. Compare matching states when a reference exists.
Magnify text edges, alignment, and spacing. Inspect focus, loading, and recovery states in the running interface.
Check that the original content and actions still work after visual changes.
Screenshots show layout. Test interactions directly to check behavior.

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
