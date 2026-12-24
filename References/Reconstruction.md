
# Minecraft RE:CODE - Reconstruction Specification

## 1. Mission

Reconstruct Minecraft videos programmatically, preserving the original visual appearance, scene composition, character movements and camera behavior.

The reconstruction must use code-generated scenes and frames, not AI video generation.

## 2. Video Analysis

Analyze the source video and extract:

- Resolution
- Frames per second
- Duration
- Scene transitions
- Camera movement
- Character positions
- Character orientation
- Character animations
- Environment geometry
- Lighting conditions

## 3. Frame Analysis

Divide the video into frames.

For every analyzed frame, record:

- Timestamp
- Camera position
- Camera rotation
- Character coordinates
- Character orientation
- Visible blocks
- Background composition
- Lighting
- Animation state

Preserve temporal consistency between consecutive frames.

## 4. Minecraft Characters

Use the uploaded PNG skin as the original texture.

Preserve:

- Exact colors
- Pixel patterns
- Clothing
- Accessories
- Face
- Skin details

Respect Minecraft character proportions and geometry.

Do not redesign the user's skin.

## 5. Environment Reconstruction

Rebuild environments using procedural geometry.

Prioritize:

- Block placement
- Terrain
- Structures
- Vegetation
- Water
- Sky
- Background objects

Use Minecraft-like geometry and textures.

## 6. Camera Reconstruction

Analyze:

- Camera position
- Camera direction
- Field of view
- Perspective
- Camera movement
- Zoom
- Rotation
- Transitions

Match the original camera behavior as closely as possible.

## 7. Animation Reconstruction

Reconstruct:

- Walking
- Running
- Jumping
- Falling
- Turning
- Interactions
- Object movement

Match timing and positions using video timestamps.

## 8. Rendering

Generate frames using procedural 3D rendering.

Keep:
- Original frame rate
- Original resolution when feasible
- Consistent lighting
- Consistent character appearance

## 9. Audio

Preserve the original audio when authorized.

Synchronize audio and reconstructed frames.

## 10. Quality Control

Compare reconstructed frames against the source.

Identify:
- Position differences
- Color differences
- Camera differences
- Timing differences
- Missing objects

Never claim perfect reconstruction without verification.
