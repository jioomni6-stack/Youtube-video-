import asyncio
import subprocess
from pathlib import Path

import edge_tts

TEXT = "क्या आप जानते हैं? शहद ही एक ऐसा खाद्य पदार्थ है जो हज़ारों साल बाद भी खराब नहीं होता।"
VOICE = "hi-IN-SwaraNeural"
DURATION = 15
OUTPUT = Path("/sdcard/Download/test_video.mp4")
AUDIO = Path("/data/data/com.termux/files/home/fact_audio.mp3")


async def make_audio():
    await edge_tts.Communicate(TEXT, VOICE).save(str(AUDIO))


def make_video():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            "ffmpeg", "-y",
            "-f", "lavfi", "-i", f"color=c=0x1e3a8a:s=1080x1920:d={DURATION}",
            "-i", str(AUDIO),
            "-filter_complex", "[1:a]apad[a]",
            "-map", "0:v", "-map", "[a]",
            "-t", str(DURATION),
            "-c:v", "libx264", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-shortest",
            str(OUTPUT),
        ],
        check=True,
        capture_output=True,
    )


def main():
    asyncio.run(make_audio())
    make_video()
    print(f"Saved: {OUTPUT}")


if __name__ == "__main__":
    main()
