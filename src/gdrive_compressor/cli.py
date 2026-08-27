import sys
from pathlib import Path

from gdrive_compressor.video.compressor import VideoCompressor


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: gdrive-compressor <input_video_path> [output_video_path]")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    if not input_path.exists():
        print(f"Error: file not found: {input_path}")
        sys.exit(1)

    output_path = Path(sys.argv[2]) if len(sys.argv) > 2 else None

    original_size = input_path.stat().st_size
    print(f"Compressing {input_path} ({original_size / 1_000_000:.2f} MB)...")

    compressor = VideoCompressor()
    output_path = compressor.compress(input_path, output_path)

    compressed_size = output_path.stat().st_size
    print(f"Done: {output_path} ({compressed_size / 1_000_000:.2f} MB)")


if __name__ == "__main__":
    main()
