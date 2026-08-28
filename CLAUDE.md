# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Project

GDrive Compressor — a cross-platform Python CLI that will eventually authenticate a
user's Google Drive, find videos, download them, compress them locally with FFmpeg,
upload the compressed version back, verify it, and trash the cloud original. Full
vision, architecture, and roadmap live in [README.md](README.md) — read it for
context beyond the current iteration.

**Repo status:** package scaffolded under `src/gdrive_compressor/`. Iteration 1
(single file) and Iteration 2 (local folder batch) are implemented; everything else
below is still greenfield.

## Implemented so far

### Iteration 1 — single file

- `VideoCompressor.compress()`
  ([video/compressor.py](src/gdrive_compressor/video/compressor.py)) runs
  `ffmpeg -vcodec libx264 -crf 28 -preset medium -acodec aac` on one input file.
  No user-facing quality/codec options — fixed defaults only.
- CLI: `gdrive-compressor <input_video_path> [output_video_path]`. Defaults to
  `<name>_compressed<ext>` alongside the input if no output path is given.
- Original input file is never modified or deleted.

### Iteration 2 — local folder batch

- `process_folder()`
  ([pipeline/processor.py](src/gdrive_compressor/pipeline/processor.py)) scans a
  folder (top-level only, not recursive) for files matching `VIDEO_EXTENSIONS`,
  compresses each via `VideoCompressor`, and writes `<name>_comp<ext>` into the
  output folder.
- CLI: `gdrive-compressor <input_folder> <output_folder>` — folder mode is detected
  automatically when the first argument is a directory.
- Skip-existing: if `<name>_comp<ext>` already exists in the output folder, that
  file is skipped instead of re-compressed. This lets an interrupted batch run be
  resumed by just re-running the same command. It's a plain existence check, not a
  persistent state/log file, and there's no retry-on-failure.
- A single file's FFmpeg failure is caught and reported; the batch continues with
  the remaining files rather than aborting.

## Next iteration scope

Still explicitly **out of scope** — do not build unless asked:

- Google Drive / OAuth / authentication.
- Upload, verification, trashing cloud files.
- Recursive folder scanning into subfolders.
- Retry-on-failure, persistent logs/state, config files.
- Custom compression presets or CLI flags for quality/codec (default only).

If a request seems to call for any of the above, flag that it's outside current
scope rather than quietly expanding it.

## Conventions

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
