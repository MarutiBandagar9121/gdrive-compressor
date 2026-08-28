import time
from pathlib import Path

from gdrive_compressor.video.compressor import VideoCompressor

VIDEO_EXTENSIONS = {".mp4", ".mov", ".avi", ".mkv", ".webm", ".flv", ".wmv", ".m4v"}


def find_videos(input_dir: Path) -> list[Path]:
    return sorted(
        p for p in input_dir.iterdir()
        if p.is_file() and p.suffix.lower() in VIDEO_EXTENSIONS
    )


def process_folder(input_dir: Path, output_dir: Path) -> None:
    input_dir = Path(input_dir)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    compressor = VideoCompressor()
    videos = find_videos(input_dir)

    if not videos:
        print(f"No video files found in {input_dir}")
        return

    print(f"Found {len(videos)} video(s) in {input_dir}")

    succeeded = 0
    failed = 0
    skipped = 0

    for video_path in videos:
        output_path = output_dir / f"{video_path.stem}_comp{video_path.suffix}"
        original_size = video_path.stat().st_size

        if output_path.exists():
            print(f"Skipping {video_path.name} (already compressed: {output_path.name})")
            skipped += 1
            continue

        print(f"Compressing {video_path.name} ({original_size / 1_000_000:.2f} MB)...")

        start = time.perf_counter()
        try:
            compressor.compress(video_path, output_path)
        except RuntimeError as exc:
            print(f"  Failed: {exc}")
            failed += 1
            continue
        elapsed = time.perf_counter() - start

        compressed_size = output_path.stat().st_size
        saved = (1 - compressed_size / original_size) * 100 if original_size else 0
        print(f"  Done: {output_path.name} ({compressed_size / 1_000_000:.2f} MB, {saved:.0f}% smaller) in {elapsed:.1f}s")
        succeeded += 1

    print(f"\n{succeeded} succeeded, {failed} failed, {skipped} skipped out of {len(videos)}")
