"""Blender pilot in metres. Adds a separate scene without saving files."""
from itertools import combinations
from math import pi

import bpy


# Rectangles use x, y, width, depth. Clearances are illustrative design choices.
SWING = (0.45, 0, 1.10, 1.10)
PATH = (0.60, 0, 0.90, 4)
FURNITURE = {
    "Sofa": (2, 2.9, 2.4, 0.9, 0.8),
    "Table": (2.5, 1.6, 1.4, 0.7, 0.45),
    "Console": (2.1, 0.1, 2.2, 0.4, 0.6),
}


def overlaps(a, b):
    return all(a[i] < b[i] + b[i+2] and b[i] < a[i] + a[i+2] for i in (0, 1))


def validate(items):
    for name, rect in items.items():
        x, y, w, d, h = rect
        if min(w, d, h) <= 0 or min(x, y) < 0 or x+w > 5 or y+d > 4 or h > 2.7:
            raise ValueError(f"Outside room or invalid dimensions: {name}")
        if overlaps(rect, SWING):
            raise ValueError(f"Door conflict: {name}")
        if overlaps(rect, PATH):
            raise ValueError(f"Path conflict: {name}")
    for a, b in combinations(items, 2):
        if overlaps(items[a], items[b]):
            raise ValueError(f"Furniture overlap: {a}, {b}")


def build():
    validate(FURNITURE)
    scene = bpy.data.scenes.new("ArchViz pilot")
    scene.unit_settings.system = 'METRIC'
    scene.frame_end = 25

    def box(name, x, y, w, d, h, z=0):
        mesh = bpy.data.meshes.new(name)
        vertices = [(i, j, k) for k in (0, h) for i, j in [(0, 0), (w, 0), (w, d), (0, d)]]
        faces = [(0, 3, 2, 1), (4, 5, 6, 7)]
        faces.extend((i, (i+1)%4, (i+1)%4+4, i+4) for i in range(4))
        mesh.from_pydata(vertices, [], faces)
        mesh.update()
        obj = bpy.data.objects.new(name, mesh)
        scene.collection.objects.link(obj)
        obj.location = (x, y, z)
        return obj

    box("Floor", 0, 0, 5, 4, 0.1, -0.1)
    for x in (-0.1, 5):
        box("Side", x, 0, 0.1, 4, 2.7)
    box("Front left", 0, -0.1, 0.5, 0.1, 2.7)
    box("Front right", 1.52, -0.1, 3.48, 0.1, 2.7)
    box("Lintel", 0.5, -0.1, 1.02, 0.1, 0.6, 2.1)
    box("Back left", 0, 4, 1.5, 0.1, 2.7)
    box("Back right", 3.5, 4, 1.5, 0.1, 2.7)
    box("Below window", 1.5, 4, 2, 0.1, 0.9)
    box("Above window", 1.5, 4, 2, 0.1, 0.5, 2.2)
    for name, rect in FURNITURE.items():
        box(name, *rect)
    door = box("Door", 0.51, 0, 1, 0.04, 2.08)
    for frame, angle in [(1, 0), (25, pi/2)]:
        door.rotation_euler.z = angle
        door.keyframe_insert(data_path="rotation_euler", frame=frame)
    scene.view_layers[0].update()
    scene.frame_set(1)
    return scene


if __name__ == "__main__":
    print(build().name)
