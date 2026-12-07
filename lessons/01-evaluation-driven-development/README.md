# Replay the laptop check

Use **Code → Download ZIP** from the [repository home](../../), then unzip it and open this lesson folder. Open a terminal in the folder containing `desk_check.py`. The file uses Python 3.6 or later and runs offline. This edition was tested with Python 3.12.

1. Read `screen` in `desk_check.py`. `reply` is the observed answer. `fact` looks for the literal duration. `cite` looks for the exact passage ID. `and` requires both.
2. Predict what the screen will report for each saved reply. Run `python3 desk_check.py` on macOS or Linux, or `py -3 desk_check.py` on Windows.

```text
Recorded baseline  FAIL
Recorded candidate  FAIL
Authored control  PASS
Authored extra-week probe  PASS
```

3. Read passage A in full. “Standard loaner laptops must be returned within 14 calendar days.” Which passing reply promises something extra? The last one grants an automatic week. None of the desk’s four supplied passages grants that extension. A full review rejects it.
4. Change `[A]` to `[B]` in the authored control and rerun. Predict which result will change. Restore `[A]` and replace `14` with `fourteen`. The rule also misses this valid paraphrase. Which limitation would you document first?

The first two replies came from the archived laptop case. The last two are teaching illustrations. This teaching screen is a simplified implementation of one check. The original six-case grader also handles other cases and limited normalization. Running this file only grades strings already in the file. It makes no new model call.
