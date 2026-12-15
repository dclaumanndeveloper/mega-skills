"""Create a small urban block study in a new collection. No files are saved."""
from itertools import combinations, product
from random import Random

import bpy
from mathutils import Vector


def build(seed=7):
    rng = Random(seed)
    city = bpy.data.collections.new("City pilot")
    bpy.context.scene.collection.children.link(city)

    def box(name, x, y, w, d, h, base=0):
        mesh = bpy.data.meshes.new(name)
        vertices = [(i * w / 2, j * d / 2, k * h)
                    for k in (0, 1) for i, j in [(-1, -1), (1, -1), (1, 1), (-1, 1)]]
        faces = [(3, 2, 1, 0), (4, 5, 6, 7)]
        faces.extend((i, (i+1)%4, (i+1)%4+4, i+4) for i in range(4))
        mesh.from_pydata(vertices, [], faces)
        mesh.update()
        obj = bpy.data.objects.new(name, mesh)
        city.objects.link(obj)
        obj.location = (x, y, base)
        return obj

    roads, lots = [], []
    for i in range(4):
        center = i * 60 - 90
        roads.append(box("Street", center, 0, 12, 192, .1, -.1))
        for y in (-60, 0, 60):
            roads.append(box("Street", y, center, 48, 12, .1, -.1))
    for x, y in product((-60, 0, 60), repeat=2):
        box("Block", x, y, 48, 48, .2)
        for dx, dy in product((-12, 12), repeat=2):
            obj = box("Building", x+dx, y+dy, rng.randint(12, 18),
                      rng.randint(12, 18), 3*rng.randint(2, 12), .2)
            lots.append((obj, x+dx, y+dy))
    bpy.context.view_layer.update()

    def bounds(obj):
        points = [obj.matrix_world @ Vector(v) for v in obj.bound_box]
        return [(min(p[i] for p in points), max(p[i] for p in points)) for i in (0, 1)]

    def overlaps(a, b):
        return all(lo < end and start < hi for (lo, hi), (start, end) in zip(a, b))

    streets = [bounds(obj) for obj in roads]
    footprints = []
    for obj, x, y in lots:
        area = bounds(obj)
        if any(lo < c-9 or hi > c+9 for (lo, hi), c in zip(area, (x, y))):
            raise ValueError(f"Setback violation: {obj.name}")
        if any(overlaps(area, street) for street in streets):
            raise ValueError(f"Street overlap: {obj.name}")
        footprints.append(area)
    if any(overlaps(a, b) for a, b in combinations(footprints, 2)):
        raise ValueError("Overlapping buildings")
    print(f"Validated {len(lots)} buildings, {len(streets)} street segments, seed {seed}")


if __name__ == "__main__":
    build()
