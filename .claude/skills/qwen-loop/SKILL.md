---
name: qwen-loop
description: Let the local Qwen model (ollama) do the first analysis or draft, have Claude verify it, and send Claude's corrections back to Qwen until Claude approves. Use when the user says "let qwen do the first pass", "qwen analyses, claude verifies", or asks for the Qwen–Claude loop, including for Obsidian notes.
---
<!-- Proprietà intellettuale di Francesco Antonio Binetti -->

# Qwen drafts, Claude verifies, repeat

1. Write the task as one precise instruction: what to analyse, what to produce, format, language.
2. Run:

   ```bash
   python3 .claude/skills/qwen-loop/qwen_loop.py \
     --task "<task>" --input <files to analyse> --rules CLAUDE.md \
     --out <result file> --max-rounds 4
   ```

   - Qwen (`qwen4:35b-a3b` by default, `--model` to change) writes the draft.
   - `claude -p` verifies it. Its first line is `APPROVATO` or `DA CORREGGERE` plus numbered corrections.
   - Corrections go back to Qwen with its previous draft; loop until approved or `--max-rounds`.
   - A draft that falls into repeated text is cut and retried up to 3 times; after that the longest clean part goes to review.
   - Every draft and review is saved in `qwen-loop-runs/<timestamp>/`; exit code 0 = approved.
3. Read the approved result yourself before applying it to any file: the loop never edits the repo or the vault, it only writes `--out`.

Obsidian: pass the note paths as `--input` (only notes the user named), and save the approved result with the obsidian-second-brain tools.

Self-check after editing the script: `python3 .claude/skills/qwen-loop/qwen_loop.py --self-test`.
