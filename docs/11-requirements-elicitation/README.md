# Requirements elicitation

The working copy of our elicitation work, in reading order. Snapshots we submitted are frozen in [deliverables](../10-deliverables/).

All three interview stakeholders were simulated, so their answers are hypotheses, not evidence.

1. [Traceability IDs](00-ids.md)
2. [Frame the problem](01-context.md)
3. [Stakeholders](02-stakeholders.md)
4. [Interview preparation](03-interview-prep.md)
5. [Interviews](04-interviews/)
   - [I1](04-interviews/s1-seeker/README.md), student seeking help
   - [I2](04-interviews/s2-provider/README.md), student providing help
   - [I3](04-interviews/s3-tiago/README.md), generic FEUP student (Tiago Moreira)
6. [Synthesis across interviews](05-synthesis.md)
7. [Elicitation workshop](06-workshop/)

## Building the report

[`scripts/build-elicitation-report.sh`](../../scripts/build-elicitation-report.sh) joins these files (not the README indexes) into `build/elicitation-report.md` and appends the trace matrix from [`scripts/trace.sh`](../../scripts/trace.sh). Files go in filename order, so give any new file a numeric prefix that puts it in the right place.
