# Test results

Command: `python3 main.py` (run twice: once on the first draft, once
after revising the line).

Output:

```
When you presented my 2 a.m. fix at all-hands as your 'overnight breakthrough,' the only thing you actually built was my resignation letter.
```

Gate checks asserted in main.py, all passing:

- Length 140 characters, inside the 1-200 character gate.
- Single line (no newline in the entry).
- Specific boss moment named (2 a.m. fix presented at all-hands).
- `/output/entry.txt` written with the same line (verified locally
  with `cat /output/entry.txt`).
