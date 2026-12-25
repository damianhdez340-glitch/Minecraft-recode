
import json
import os
import sys

def create_scene(scene_data, output_path="scene.json"):

    blocks = scene_data.get("blocks", [])

    scene = {
        "project": "MINECRAFT RE:CODE",
        "engine": "Procedural Scene Builder",
        "world": {
            "type": "voxel",
            "block_size": 1.0,
            "blocks": []
        },
        "camera": {
            "position": [0, 5, 10],
            "rotation": [0, 0, 0],
            "fov": 70
        },
        "lighting": {
            "type": "sun",
            "intensity": 1.0
        }
    }

    for block in blocks:
        scene["world"]["blocks"].append({
            "position": block.get("position", [0, 0, 0]),
            "type": block.get("type", "grass"),
            "size": [1, 1, 1]
        })

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(scene, file, indent=4)

    print(f"Scene created: {output_path}")
    print(f"Blocks: {len(blocks)}")

    return scene


if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Usage: python scene.py scene_input.json")
        sys.exit(1)

    input_path = sys.argv[1]

    if not os.path.exists(input_path):
        print("Input file not found")
        sys.exit(1)

    with open(input_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    create_scene(data)
