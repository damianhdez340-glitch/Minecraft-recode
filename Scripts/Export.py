
import os
import subprocess
import argparse

def export_video(frames_dir, output, fps, audio=None):

    if not os.path.isdir(frames_dir):
        raise FileNotFoundError("Frames directory not found")

    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)

    command = [
        "ffmpeg",
        "-y",
        "-framerate", str(fps),
        "-i", os.path.join(frames_dir, "frame_%06d.png")
    ]

    if audio and os.path.isfile(audio):
        command.extend(["-i", audio])
        command.extend([
            "-map", "0:v:0",
            "-map", "1:a:0",
            "-c:a", "aac",
            "-shortest"
        ])

    command.extend([
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        output
    ])

    subprocess.run(command, check=True)

    if not os.path.isfile(output):
        raise RuntimeError("Video export failed")

    print("Export completed:", output)


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument("--frames", required=True)
    parser.add_argument("--output", default="output.mp4")
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--audio", default=None)

    args = parser.parse_args()

    export_video(
        args.frames,
        args.output,
        args.fps,
        args.audio
    )
