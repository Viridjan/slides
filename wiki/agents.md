# Agents working in the repo

## Claude Code and Codex in parallel

Both often work at the same time. `AGENTS.md` (Codex) is a symlink to `CLAUDE.md`, so both read the same rules. To avoid overwriting each other:

- check `git status` and `git log` first; a clean tree does not mean nobody is working;
- read a file from disk right before editing it;
- stage files explicitly, never `git add -A`;
- leave untracked files you did not create alone;
- write durable knowledge as rules in `CLAUDE.md` or as pages here, not as a changelog.

Codex plugins live in `.agents/` and `.codex-plugins/`; Codex may also keep worktrees under `.claude/worktrees/`.

## Project skills

`.claude/skills/` holds project-scoped skills: slide generators (`slides-generator`, `frontend-slides`, `academic-pptx`) and `qwen-loop`.

## qwen-loop

`.claude/skills/qwen-loop/qwen_loop.py` lets the local Qwen model draft and Claude check:

1. Qwen (`qwen4:35b-a3b` through ollama at `localhost:11434`) writes a first analysis or draft from `--task`, `--input` and optional `--rules`.
2. `claude -p` verifies it and answers `APPROVATO` or `DA CORREGGERE` with the corrections.
3. Corrections go back to Qwen, up to `--max-rounds` (default 4).

It only writes `--out` and logs each round in `qwen-loop-runs/<timestamp>/` (ignored by git); it never edits the repo or a vault. Exit code 0 means approved. `--self-test` checks the verdict parser and the loop detector.

Long drafts used to end in repeated text or endless lists of synonyms, probably because of the repetition penalties. The script now turns the penalties off, watches the text as it streams, cuts a looping draft and retries up to 3 times (2026-12-26).

## Owner notes

`SUGGESTIONS.md` is written by the supersystem `/route` skill from the owner's Joplin notes. Agents apply what fits and then delete it; it is never committed.

## End of session

`/sync` updates `CLAUDE.md`, the README and this wiki, saves memories, commits and pushes the branch.
