import subprocess
from pathlib import Path


class VideoCompressor:
    """Compresses a video file with FFmpeg using fixed, sensible default settings."""

    def __init__(self, ffmpeg_path: str = "ffmpeg"):
        self.ffmpeg_path = ffmpeg_path

    def compress(self, input_path: Path, output_path: Path | None = None) -> Path:
        input_path = Path(input_path)

        if output_path is None:
            output_path = input_path.with_name(f"{input_path.stem}_compressed{input_path.suffix}")
        else:
            output_path = Path(output_path)

        command = [
            self.ffmpeg_path,
            "-i", str(input_path),
            "-vcodec", "libx264",
            "-crf", "28",
            "-preset", "medium",
            "-acodec", "aac",
            "-y",
            str(output_path),
        ]

        result = subprocess.run(command, capture_output=True, text=True)

        if result.returncode != 0:
            raise RuntimeError(f"FFmpeg failed to compress '{input_path}':\n{result.stderr}")

        return output_path
