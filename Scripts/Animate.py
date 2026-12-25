
import json
import os
import sys

def create_animation(animation_data, output_path="animation.json"):

    animation = {
        "project": "MINECRAFT RE:CODE",
        "animation_fps": animation_data.get("fps", 30),
        "duration": animation_data.get("duration", 5),
        "keyframes": [],
        "camera_keyframes": []
    }

    for frame in animation_data.get("keyframes", []):
        animation["keyframes"].append({
            "time": frame.get("time", 0),
            "position": frame.get("position", [0, 0, 0]),
            "rotation": frame.get("rotation", [0, 0, 0]),
            "action": frame.get("action", "idle")
        })

    for frame in animation_data.get("camera", []):
        animation["camera_keyframes"].append({
            "time": frame.get("time", 0),
            "position": frame.get("position", [0, 5, 10]),
            "rotation": frame.get("rotation", [0, 0, 0])
        })

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(animation, file, indent=4)

    print("Animation data created:", output_path)
    return animation


if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Usage: python animate.py animation_input.json")
        sys.exit(1)

    input_path = sys.argv[1]

    if not os.path.exists(input_path):
        print("Animation input not found")
        sys.exit(1)

    with open(input_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    create_animation(data)
