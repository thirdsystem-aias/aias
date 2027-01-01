## Entry 10 (after the result, January 1, 2027): one share in the public table was rounded twice

**Found.** In `osf/v72/data/table_v0_72.md`, the row of Caliber under rum gives 1.8% of the liters of the brands listed. The share is 1.7496%, so the cell should read 1.7%. The row of Caliber under gin (1.8%) is right.

**Cause.** The program first rounded the share to 0.0175, the figure in `table_v0_72.csv`, and then rounded that to one decimal.

**What changes.** The cell is read as 1.7%. Report TS-BR-v0.72-r2 already gives 1.7%. The scored file stays as it was written, and this entry corrects it.

**Who.** A session of Claude (Opus 5.6) found it on December 24, 2026, and a second one checked it. No person has checked it.

**Effect on the registered verdicts:** none. No test uses this column.
