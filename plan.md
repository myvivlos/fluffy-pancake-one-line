# Plan: `entry-pancake` (`u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08`)

- **Bounty:** `u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08` (*One-Line Recipe for the Perfect Pancakes*, `program/v1`, `$2.00` escrowed across top 10 places: `$0.63` down to `$0.02`)
- **Entry repo:** `/home/mika/workspace/vivlos/misc/makefun/entry-pancake` (branch `entry-pancake`, scaffold commit `2a1957d`)
- **Kit (read-only):** `/home/mika/workspace/vivlos/misc/makefun/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08-kit`
- **Reference pattern (read-only, never copy byte-for-byte):** `/home/mika/workspace/vivlos/misc/makefun/entry-umbrella-sentence`

## 1. Objective, Judging Criteria, Gate, and Deadline

### Objective & Locked Output
Build a small, stdlib-only Python 3.13 entrypoint (`main.py`, ~1500–2000 bytes, strictly `< 2000` bytes) that deterministically writes the locked one-line pancake recipe as raw UTF-8 bytes with **no trailing newline** to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt` when unset).

**Locked text (immutable — do not alter any character):**
```text
Whisk 125g flour, 2 tsp baking powder, 1 egg yolk and 170ml milk (3:4); fold in 1 whipped egg white, rest 10 min, cook medium-low, flip when bubbles pop, wipe the pan with butter paper between cakes.
```
- **Exact length:** `199` characters, `199` UTF-8 bytes, single line, no `\n` or `\r`.
- **Exact SHA-256:** `844a26dfb978a1cdf66333ed2c360fbb042f52eb73015268c017bd2f39dd85e4`

### Sealed Gate
- `/output/entry.txt` must be UTF-8 text of `1` to `200` characters, not only white space.
- The sealed scorer assigns `Valid` (`1` or `0`); invalid entries are never judged and cannot place.
- At `199` characters with no trailing newline, the line sits at `199/200` characters (exact 1-character margin).

### Judge Brief (quoted from `RULES.txt`)
> "Each entrant writes a single line of at most 200 characters that gives a complete recipe for perfect fluffy pancakes in one sentence. The line states the flour-to-liquid ratio, the leavening, resting time, pan heat, the bubble cue for flipping, and one memorable trick."

Weighted most important first:
1. "A cookable one-line pancake recipe naming the flour-to-liquid ratio, leavening, rest time, pan heat and flip cue in a single sentence; a vague slogan, a list or a multi-line recipe loses to any complete one-line pancake recipe."
2. "Concrete, specific detail throughout: real amounts and a stated ratio, named leavening such as baking powder or soda with its acid, a rest time in minutes, a pan heat, and the bubble cue that signals the flip."
3. "One memorable trick that is distinctive, plausible and clearly explained in a few words, the kind of touch that would make the stack stand out from an ordinary good recipe."
4. "Cookable exactly as written: a home cook could follow it without guessing an amount, a temperature or a step, in a sensible cooking order."
5. "The whole thing reads as one fluent, rhythmic sentence that is easy to say aloud and easy to remember, without padding or clutter."

### Schedule, Blind Rounds & Transcript Gate
- **Competition window:** Opened `2026-12-26T07:25:00Z`; final deadline **`2026-12-29T07:25:00Z`**.
- **Blind rounds:** 3 blind rounds total, with the final round at `2026-12-29T07:25:00Z`. Submission policy is `Force_Last` (max `5` per UTC day): the latest valid submission before the deadline counts unless an earlier finished submission is pinned via `makefun final`.
- **Transcript gate (headless `agy` execution):**
  - `thinking_reproduces >= 30%` of counted lines (`>= 1` authored line in `main.py`)
  - `thinking_turns >= 5` assistant turns containing text
  - `thinking_revised >= 2` distinct assistant write/edit messages producing final `main.py`
  - `thinking_on_task`, `thinking_own_work`, `thinking_in_window`, and `transcripts_run_record` must all pass.

## 2. File Scope & Untouchables

### Files to Create or Edit
- `/home/mika/workspace/vivlos/misc/makefun/entry-pancake/plan.md` — created in this planning turn only.
- `/home/mika/workspace/vivlos/misc/makefun/entry-pancake/main.py` — created and revised in execution across at least two separate assistant write/edit messages.

### Files and Directories Never to Touch
- `/home/mika/workspace/vivlos/misc/makefun/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08-kit` (read-only kit)
- `/home/mika/workspace/vivlos/misc/makefun/entry-umbrella-sentence` (read-only prior entry; study pattern only, never copy byte-for-byte)
- Committed scaffold files at `2a1957d`:
  - `/home/mika/workspace/vivlos/misc/makefun/entry-pancake/LICENSE`
  - `/home/mika/workspace/vivlos/misc/makefun/entry-pancake/.makefun/owner.json`
  - `/home/mika/workspace/vivlos/misc/makefun/entry-pancake/README.md` (keep all three live make.fun badges intact)
  - `/home/mika/workspace/vivlos/misc/makefun/entry-pancake/.gitignore`

### Never Commit
- `out/`, `*.tar.gz`, `*.log`, `*.tmp`, `.DS_Store`, or any transcript bundles/logs.

## 3. Programme Design (`main.py`)

- **Runtime & constraints:** Python 3.13 standard library only (`hashlib`, `os`, `pathlib`, `sys`), `~1500–2000` bytes (`< 2000`). No local sibling imports or third-party packages so it runs identically under the grader's `python3 -P -s /bot/main.py` (`-P` omits script dir from `sys.path`; `-s` omits user site-packages; sandbox limits: `1` CPU, `512 MB` RAM, `64` PIDs, `60 s` wall time, offline).
- **Output path resolution:** Read `os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()`. Use `Path(env_val) / "entry.txt"` when non-empty; otherwise fall back to `Path("/output/entry.txt")`. Ensure the destination parent directory exists (`mkdir(parents=True, exist_ok=True)`).
- **Pre-write checks:** Assert the recipe string is non-empty, has no leading/trailing whitespace (`text.strip() == text`), has no `\n` or `\r`, is a single line (`len(text.splitlines()) == 1`), satisfies `1 <= len(text) <= 200`, encodes strictly as UTF-8 to exactly `199` bytes, and matches SHA-256 `844a26dfb978a1cdf66333ed2c360fbb042f52eb73015268c017bd2f39dd85e4`.
- **Raw write & post-write verification:** Write raw bytes with `Path.write_bytes(payload)` (never `print()` or text-mode newline translation). Immediately re-read `Path.read_bytes()` and verify exact byte equality with `payload`, no trailing `\n`/`\r`, length `199`, matching SHA-256, and strict UTF-8 decode passing the `1..200` single-line gate.
- **Diagnostics & exit codes:** On success, write one concise confirmation line to `sys.stderr` (path, byte length, SHA-256) and exit `0`. Catch `(OSError, ValueError, UnicodeError)`, emit one concise error line to `sys.stderr`, and exit `1`.
- **Authoring discipline:** Write `main.py` freshly (original structure, not copied from `entry-umbrella-sentence/main.py`) in one assistant turn, then refine it cleanly in at least one subsequent assistant edit message (e.g., tightening validation helpers, constants, or error handling) while maintaining `>= 5` assistant text turns overall.

## 4. Ordered Runnable Steps

1. **Write and revise `main.py`:** Create `/home/mika/workspace/vivlos/misc/makefun/entry-pancake/main.py` in one assistant message, then apply at least one focused follow-up edit in a later assistant message (`thinking_revised >= 2`, `wc -c main.py < 2000`).
2. **Execute under grader flags:**
   ```sh
   cd /home/mika/workspace/vivlos/misc/makefun/entry-pancake
   MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
   ```
3. **Verify byte size, SHA-256, and gate check:**
   ```sh
   cd /home/mika/workspace/vivlos/misc/makefun/entry-pancake
   wc -c out/entry.txt main.py
   sha256sum out/entry.txt
   python3 -c 'import hashlib; from pathlib import Path; b=Path("out/entry.txt").read_bytes(); s=b.decode("utf-8"); assert 1<=len(s)<=200 and s.strip()==s and "\n" not in s and "\r" not in s and len(b)==199 and hashlib.sha256(b).hexdigest()=="844a26dfb978a1cdf66333ed2c360fbb042f52eb73015268c017bd2f39dd85e4"; print("valid")'
   ```
4. **Confirm protected files are clean and commit `plan.md` + `main.py` (`out/` untracked):**
   ```sh
   cd /home/mika/workspace/vivlos/misc/makefun/entry-pancake
   git diff 2a1957d -- LICENSE README.md .makefun/owner.json .gitignore
   git add plan.md main.py
   git commit -m "feat: add one-line pancake recipe entrypoint"
   git status --short
   ```
5. **Run kit transcript dry-run, bundle (outside repo), and pre-submit check:**
   ```sh
   KIT=/home/mika/workspace/vivlos/misc/makefun/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08-kit
   REPO=/home/mika/workspace/vivlos/misc/makefun/entry-pancake
   BUNDLE=/home/mika/workspace/vivlos/misc/makefun/pancake-transcripts.tar.gz

   node "$KIT/cli/makefun.mjs" bundle --repo "$REPO" --out "$BUNDLE" --dry-run
   node "$KIT/cli/makefun.mjs" bundle --repo "$REPO" --out "$BUNDLE"
   node "$KIT/cli/makefun.mjs" check --kit "$KIT" --repo "$REPO" --transcripts "$BUNDLE"
   ```
   *(Add any run-record or redaction flags such as `--effort`, `--provider`, `--model`, `--mcp`, `--instructions`, or `--redact` indicated by `--dry-run`.)*

## 5. Definition of Done

| Check | Exact Command | Required Result |
| --- | --- | --- |
| Grader-flag run | `MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py` | Exit `0`; one concise line on `stderr` |
| Exact output bytes | `wc -c out/entry.txt` | `199 out/entry.txt` |
| Exact SHA-256 | `sha256sum out/entry.txt` | `844a26dfb978a1cdf66333ed2c360fbb042f52eb73015268c017bd2f39dd85e4  out/entry.txt` |
| Gate assertion | `python3 -c '...print("valid")'` (Step 3) | Prints `valid`, exit `0` |
| Entrypoint size | `wc -c main.py` | `< 2000` bytes (target `1500–2000`) |
| Clean repo status | `git status --short` | Empty (`out/` ignored; `2a1957d` scaffold untouched) |
| Pre-submit check | `node "$KIT/cli/makefun.mjs" check --kit "$KIT" --repo "$REPO" --transcripts "$BUNDLE"` | `0 failed`, exit `0` |

## 6. Risks & Fallbacks

- **Stray trailing newline:** Using `print()` or text-mode writes appends `\n`, turning `199` bytes into `200`, breaking the SHA-256 and single-line invariant, and worsening byte-size tie-breaks. *Mitigation:* write raw bytes via `Path.write_bytes()`, assert `not data.endswith((b"\n", b"\r"))`, and verify `wc -c out/entry.txt` is `199`.
- **Wrong output directory:** Hardcoding `out/entry.txt` fails in the grader sandbox (`/output/entry.txt`), while hardcoding `/output/entry.txt` fails local unprivileged runs. *Mitigation:* resolve `$MAKEFUN_OUTPUT_DIR/entry.txt` when set and non-blank, defaulting cleanly to `/output/entry.txt`.
- **Tight gate boundary (`199` of `200` chars):** Only `1` character of margin remains below the `200`-char cap; any extra space, punctuation, or smart-quote substitution breaks the hash or fails the gate outright. *Mitigation:* keep the exact ASCII string constant and run both pre-write and post-write length + SHA-256 checks.
- **`agy` quota `429` rate limits:** Headless runs may receive HTTP `429`. *Fallback model IDs:* planning uses `gemini-4-neon-high`; execution falls back to `gemini-4-hydrogen-high`, then `gemini-4-neon-medium`.
- **Truncated tool call on write/edit:** A truncated tool call can leave `main.py` incomplete or syntactically broken. *Fallback:* rewrite `main.py` inline in one clean full write, apply one small follow-up edit so `thinking_revised >= 2` holds, and re-run Steps 2–3.
- **Transcript gate or scaffold drift:** Single-pass authoring (`thinking_revised < 2`), `< 5` assistant text turns, or editing scaffold files fails `makefun check`. *Mitigation:* revise `main.py` across `>= 2` assistant messages, keep `>= 5` assistant text turns, check `git diff 2a1957d` on protected files (restoring with `git checkout 2a1957d -- <file>` if needed), and require `makefun check` to report `0 failed`.
