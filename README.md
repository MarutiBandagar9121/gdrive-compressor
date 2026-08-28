# GDrive Compressor

A cross-platform Python CLI application for compressing videos stored in Google Drive using FFmpeg.

> **Status:** 🚧 Early development — project architecture and implementation are being built step by step. Local FFmpeg compression (single file and folder batch) is implemented; Google Drive integration has not started yet.

## What is GDrive Compressor?

GDrive Compressor is an open-source command-line tool designed to help users reduce the storage space consumed by videos in their Google Drive.

The application will allow a user to authenticate their own Google account, select a Google Drive folder (or eventually scan the entire Drive), find video files, download them one at a time, compress them locally using FFmpeg, upload the compressed version back to Google Drive, verify the upload, and then move the original cloud video to the Google Drive Trash.

The original downloaded video on the user's computer will **never be deleted automatically**. The user can review and delete local originals manually after confirming that the compressed versions are working correctly.

## Current Usage

Google Drive integration is not built yet — today the CLI only compresses **local**
files with FFmpeg using fixed default settings (`libx264`, `crf 28`, `preset
medium`, `aac` audio).

Compress a single file:

```bash
gdrive-compressor input.mp4 [output.mp4]
```

If no output path is given, it defaults to `<name>_compressed<ext>` next to the
input. The original file is never modified.

Compress every video in a folder:

```bash
gdrive-compressor input_folder output_folder
```

Folder mode is used automatically when the first argument is a directory. Each
video is written to `output_folder` as `<name>_comp<ext>`. If that file already
exists it's skipped, so re-running the same command after an interruption resumes
the batch instead of redoing finished files.

## Planned Workflow

The intended Google Drive workflow is:

```text
Google Drive
     │
     ▼
Find video files
     │
     ▼
Download original locally
     │
     ├──────────────► Keep local original
     │
     ▼
Compress with FFmpeg
     │
     ▼
Save compressed video locally
     │
     ▼
Upload compressed video to Google Drive
     │
     ▼
Verify successful upload
     │
     ▼
Move cloud original to Trash
     │
     ▼
Delete temporary local compressed file
     │
     ▼
Keep local original
     │
     ▼
Process next video
```

The application will process videos **one at a time** initially. This keeps the workflow predictable, limits local storage requirements, and makes failures easier to recover from.

## Core Goals

### 1. Safe compression

The application should never delete a user's local original video automatically.

The cloud original should only be moved to Trash **after** the compressed video has been successfully uploaded and verified.

### 2. User-owned Google accounts

Every user will authenticate their own Google account using Google's OAuth flow.

The project will not store or require Google passwords.

### 3. Local video processing

Video compression will be performed locally using **FFmpeg**.

Python will control FFmpeg and manage the surrounding workflow; FFmpeg will perform the actual video encoding.

### 4. Cross-platform

The project will be designed to work across:

- Windows
- macOS
- Linux

The core Python code should avoid unnecessary operating-system-specific behavior.

### 5. CLI-first

The first version will be a command-line application rather than a graphical application.

Example of the intended experience:

```text
$ gdrive-compressor

GDrive Compressor

1. Authenticate Google Drive
2. Select Drive folder
3. Scan videos
4. Compress videos

Videos found: 42
Total size: 18.7 GB

Start processing? [y/N]
```

The exact CLI commands and interface will be designed during development.

### 6. Open source and installable

The project will be published on GitHub and PyPI.

A user should eventually be able to install it with:

```bash
pip install gdrive-compressor
```

and run it with:

```bash
gdrive-compressor
```

Developers should also be able to clone the repository and install it locally for development.

## Technology Stack

### Python

Python will be the main programming language and will coordinate:

- Google Drive communication
- Authentication
- File management
- FFmpeg execution
- Compression workflow
- Progress reporting
- Logging
- Error handling
- Configuration

### FFmpeg

FFmpeg is a separate open-source multimedia application, not a Python package.

GDrive Compressor will invoke FFmpeg from Python to perform video compression.

Conceptually:

```text
Python application
       │
       ▼
   FFmpeg process
       │
       ▼
Compressed video
```

### Google Drive API

The Google Drive API will be used for:

- Authentication
- Finding video files
- Reading file metadata
- Downloading videos
- Uploading compressed videos
- Moving original files to Trash

## Planned Project Architecture

The project will be structured as a proper Python package instead of putting all functionality into one script.

The structure will evolve as development progresses, but the intended architecture is approximately:

```text
gdrive-compressor/
│
├── src/
│   └── gdrive_compressor/
│       ├── __init__.py
│       ├── cli.py
│       ├── config.py
│       │
│       ├── drive/
│       │   ├── __init__.py
│       │   ├── auth.py
│       │   └── client.py
│       │
│       ├── video/
│       │   ├── __init__.py
│       │   ├── compressor.py
│       │   └── metadata.py
│       │
│       ├── pipeline/
│       │   ├── __init__.py
│       │   └── processor.py
│       │
│       └── utils/
│           ├── __init__.py
│           ├── files.py
│           └── logging.py
│
├── tests/
│
├── README.md
├── pyproject.toml
├── .gitignore
└── LICENSE
```

This structure is intentionally modular so that Google Drive functionality, video processing, CLI behavior, and the processing pipeline can be developed and tested independently.

## Development Roadmap

The project will be built incrementally.

### Phase 1 — Project Foundation

Set up the Python project properly:

- Git repository
- Python virtual environment
- `pyproject.toml`
- Package structure
- Basic CLI entry point
- Dependency management
- Git configuration
- Initial README and license

### Phase 2 — Local Video Compression ✅ Implemented

Before integrating Google Drive, build the local compression engine.

```text
Local input folder
       │
       ▼
Find videos
       │
       ▼
FFmpeg
       │
       ▼
Output folder
```

The application should be able to:

- [x] Find supported video files
- [x] Process videos one by one
- [x] Invoke FFmpeg
- [x] Report original and compressed sizes
- [x] Handle FFmpeg failures (per-file, batch continues)
- [x] Preserve the original file
- [x] Skip files already compressed in the output folder (basic resume)
- [ ] Progress tracking beyond per-file start/done logging

### Phase 3 — CLI Experience

Build a useful command-line interface with:

- Commands/options
- Help messages
- Progress indicators
- Configuration
- Logging
- Clear error messages
- Dry-run support

### Phase 4 — Google Authentication

Implement Google OAuth so that users can authenticate their own Google accounts.

The application should:

- Open the user's browser when authentication is required
- Obtain the required Google Drive permissions
- Store the local OAuth token securely
- Reuse the token on subsequent runs
- Never require the user's Google password

### Phase 5 — Google Drive Integration

Add the ability to:

- Select a Drive folder by ID
- List videos in the folder
- Read video metadata
- Eventually support scanning the entire Drive
- Download individual videos

### Phase 6 — Complete Drive Compression Pipeline

Combine everything:

```text
Find video
    ↓
Download original
    ↓
Compress locally
    ↓
Upload compressed version
    ↓
Verify upload
    ↓
Move cloud original to Trash
    ↓
Delete local temporary compressed file
    ↓
Keep local original
```

The pipeline will include safeguards so that a failed download, compression, upload, or verification does not result in the cloud original being removed.

### Phase 7 — Reliability

Add production-quality behavior:

- Retry failed operations
- Resume interrupted processing
- Avoid processing the same video unnecessarily
- Graceful Ctrl+C handling
- Persistent logs
- Detailed error reporting
- Validation before deleting/trashing cloud originals
- Recovery after application or system interruption

### Phase 8 — Testing

Add automated tests for:

- File discovery
- Configuration
- Compression logic
- FFmpeg interaction
- Google Drive operations
- Pipeline behavior
- Error scenarios
- Recovery behavior

External services such as Google Drive will be isolated behind interfaces/mocks where appropriate so that most tests can run without making real Drive changes.

### Phase 9 — Packaging

Prepare the project for distribution:

```bash
pip install gdrive-compressor
```

Build and test the Python package locally, then publish releases to PyPI.

The GitHub repository will remain the primary source-code and development location.

## Safety Principles

Because this application can delete or trash cloud files, safety is a primary design requirement.

The application will follow these principles:

1. **Never automatically delete local originals.**
2. **Never remove a cloud original before the compressed file has been uploaded successfully.**
3. **Verify the cloud upload before modifying the original.**
4. **Prefer moving cloud originals to Google Drive Trash rather than permanent deletion.**
5. **Make destructive behavior explicit to the user.**
6. **Provide clear progress and status information.**
7. **Make interrupted operations recoverable.**

## Current Scope

### Version 1

The initial version will focus on:

- Video files only
- Google Drive
- Local FFmpeg compression
- CLI interface
- Google OAuth
- Safe cloud replacement workflow
- Cross-platform Python support
- PyPI distribution

### Future Possibilities

Image compression may be considered later, but it is intentionally outside the initial scope.

Other possible future features include:

- Additional cloud storage providers
- More compression profiles
- H.264 / H.265 / AV1 options
- Resolution presets
- Custom quality settings
- Better duplicate detection
- Optional GUI

These will only be considered after the core video compression workflow is stable.

## Project Philosophy

The goal is not simply to create a script that compresses videos.

The goal is to build a **reliable, reusable, open-source Python application** that demonstrates good software engineering practices while solving a practical problem.

The project will therefore prioritize:

- Clean architecture
- Simple interfaces
- Safety
- Testability
- Cross-platform compatibility
- Good documentation
- Recoverability
- Maintainability

---

**Project name:** `gdrive-compressor`

**Package name:** `gdrive_compressor`

**CLI command:** `gdrive-compressor`

**Scope:** Video compression for Google Drive
