
import cv2
import json
import os
import sys

def analyze_video(video_path, output_path="analysis.json"):
    if not os.path.exists(video_path):
        raise FileNotFoundError(f"Video not found: {video_path}")

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise RuntimeError("Could not open video")

    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    duration = frame_count / fps if fps > 0 else 0

    analysis = {
        "project": "MINECRAFT RE:CODE",
        "video": os.path.basename(video_path),
        "fps": fps,
        "width": width,
        "height": height,
        "frame_count": frame_count,
        "duration_seconds": duration,
        "frames": []
    }

    sample_interval = max(int(fps), 1)

    frame_index = 0

    while True:
        success, frame = cap.read()

        if not success:
            break

        if frame_index % sample_interval == 0:
            timestamp = frame_index / fps if fps > 0 else 0

            analysis["frames"].append({
                "frame": frame_index,
                "timestamp": timestamp,
                "brightness": float(frame.mean()),
                "resolution": [width, height]
            })

        frame_index += 1

    cap.release()

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(analysis, file, indent=4)

    print(json.dumps({
        "status": "success",
        "output": output_path,
        "frames_analyzed": len(analysis["frames"]),
        "duration": duration
    }, indent=4))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python analyze.py video.mp4")
        sys.exit(1)

    analyze_video(sys.argv[1])
