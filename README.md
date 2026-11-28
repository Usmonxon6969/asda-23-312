# ASDA — Advanced Software Design & Architecture (coursework)

Student: **Usmonxon Abbosov** · Group **23-312 SW** · PDP University · Pearson BTEC Level 6, Unit 3

| Lesson | Topic | Files |
|---|---|---|
| L01 | Course introduction: subject, roadmap, expectations | [worksheets/L01.md](worksheets/L01.md) |
| P01 | Workshop & project baseline — fictional concert ticket app (20 tickets, 1 per customer, no payment) | [worksheets/P01.md](worksheets/P01.md) |
| P02 | OS introduction, kernels and process lifecycle (parent/child lab) | [worksheets/P02.md](worksheets/P02.md), [p02-lab/](p02-lab/) |

## P02 lab
```
python3 p02-lab/starter/parent.py      # Windows: py -3 p02-lab\starter\parent.py
```
- `starter/parent.py`, `starter/child.py` — supplied lab code; `child.py` is committed in its **changed** state (Step 8: `EXIT_CODE = 0`, `CPU_SECONDS = 1.50`; original values 7 and 0.75).
- `starter/my_fork_exec_wait.py` — own fork → execv → waitpid demo (Linux/macOS only).
- `output/child-result-run1.txt` (original code, exit 7) and `output/child-result.txt` (changed code, exit 0) — synthetic output only, no personal data.
- `run1.log`, `run2.log` — terminal output of both runs.

Evidence label: observed in a remote Linux sandbox (Ubuntu 24.04, Python 3.13), not a lab PC.
