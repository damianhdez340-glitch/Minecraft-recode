
import bpy
import json
import os
import sys

def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)

def create_block(position, block_type):
    bpy.ops.mesh.primitive_cube_add(
        size=1,
        location=position
    )

    block = bpy.context.object
    block.name = f"Block_{block_type}"

    return block

def setup_camera(camera_data):
    bpy.ops.object.camera_add(
        location=camera_data["position"]
    )

    camera = bpy.context.object
    camera.rotation_euler = camera_data["rotation"]

    bpy.context.scene.camera = camera

def render_scene(scene_data, output_directory):

    clear_scene()

    for block in scene_data["world"]["blocks"]:
        create_block(
            block["position"],
            block["type"]
        )

    setup_camera(scene_data["camera"])

    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE_NEXT"
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100

    os.makedirs(output_directory, exist_ok=True)

    scene.render.filepath = os.path.join(
        output_directory,
        "frame.png"
    )

    bpy.ops.render.render(write_still=True)

    print("Rendering completed!")

if __name__ == "__main__":

    if len(sys.argv) < 3:
        print("Usage: blender --background --python render.py -- scene.json output")
        sys.exit(1)

    args = sys.argv[sys.argv.index("--") + 1:]

    with open(args[0], "r", encoding="utf-8") as file:
        scene_data = json.load(file)

    render_scene(scene_data, args[1])
