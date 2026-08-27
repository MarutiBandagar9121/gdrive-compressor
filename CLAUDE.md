# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Project

GDrive Compressor — a cross-platform Python CLI that will eventually authenticate a
user's Google Drive, find videos, download them, compress them locally with FFmpeg,
upload the compressed version back, verify it, and trash the cloud original. Full
vision, architecture, and roadmap live in [README.md](README.md) — read it for
context beyond the current iteration.

**Repo status:** empty except for `README.md` and this file. No package, no
`pyproject.toml`, no source yet — everything below is greenfield.

## Current iteration (Iteration 1)

Scope is deliberately much smaller than the README's Phase 2. Build only:

- A CLI (or script) that takes **one local video file path as input**.
- Compresses it with **FFmpeg using sensible default settings** (no user-facing
  quality/codec options yet — that's a later iteration).
- Writes the result to **an output video file** (e.g. alongside the input, with a
  suffix such as `_compressed`, or to a path the user passes).
- Leaves the original input file untouched.

Explicitly **out of scope** for this iteration — do not build yet:

- Google Drive / OAuth / authentication.
- Folder scanning, batch/multi-file processing.
- Upload, verification, trashing cloud files.
- Retry/resume, persistent logs, config files.
- Custom compression presets or CLI flags for quality/codec (default only).

If a request seems to call for any of the above, flag that it's outside Iteration 1
scope rather than quietly expanding it.

## Conventions to follow once code exists

- Python package under `src/gdrive_compressor/`, matching the layout sketched in the
  README's "Planned Project Architecture" — but only create the modules the current
  iteration actually needs (e.g. `video/compressor.py`, a CLI entry point). Don't
  scaffold empty directories for later phases.
- FFmpeg is invoked as an external process via `subprocess` — it is not a Python
  dependency. Assume it must be present on `PATH`; don't vendor or auto-install it.
- Use `pathlib` and avoid OS-specific path handling so the tool stays cross-platform
  (Windows/macOS/Linux).
- Dependency and packaging metadata belongs in `pyproject.toml` (not `setup.py`).
- Never automatically delete or overwrite the user's original local file — this
  safety principle from the README applies even in this local-only iteration.
- Keep the implementation minimal: no speculative abstractions for Drive
  integration, retries, or config systems before they're actually needed.

## Testing

No test suite exists yet. When one is added, prefer isolating FFmpeg calls behind a
thin wrapper so compression logic can be tested without requiring a real FFmpeg
binary in every environment.
