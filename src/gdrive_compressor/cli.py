import sys
import time
from pathlib import Path

from gdrive_compressor.pipeline.processor import process_folder
from gdrive_compressor.video.compressor import VideoCompressor


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage:")
        print("  gdrive-compressor <input_video_path> [output_video_path]")
        print("  gdrive-compressor <input_folder> <output_folder>")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    if not input_path.exists():
        print(f"Error: path not found: {input_path}")
        sys.exit(1)

    if input_path.is_dir():
        if len(sys.argv) < 3:
            print("Error: an output folder is required when compressing a folder.")
            print("Usage: gdrive-compressor <input_folder> <output_folder>")
            sys.exit(1)
        process_folder(input_path, Path(sys.argv[2]))
        return

    output_path = Path(sys.argv[2]) if len(sys.argv) > 2 else None

    original_size = input_path.stat().st_size
    print(f"Compressing {input_path} ({original_size / 1_000_000:.2f} MB)...")

    compressor = VideoCompressor()
    start = time.perf_counter()
    output_path = compressor.compress(input_path, output_path)
    elapsed = time.perf_counter() - start

    compressed_size = output_path.stat().st_size
    print(f"Done: {output_path} ({compressed_size / 1_000_000:.2f} MB) in {elapsed:.1f}s")


if __name__ == "__main__":
    main()
