"""Blender 4.3 crossing test. Creates a separate scene without saving files."""
from itertools import combinations

import bpy


def build():
    scene = bpy.data.scenes.new("Crossing pilot")
    scene.render.fps = 24
    scene.frame_end = 288
    colors = {}

    def box(name, x, y, width, depth, height, color, z=0):
        mesh = bpy.data.meshes.new(name)
        verts = [(i * width / 2, j * depth / 2, k * height)
                 for k in (0, 1) for i, j in [(-1, -1), (1, -1), (1, 1), (-1, 1)]]
        faces = [(0, 3, 2, 1), (4, 5, 6, 7)]
        faces.extend((i, (i+1)%4, (i+1)%4+4, i+4) for i in range(4))
        mesh.from_pydata(verts, [], faces)
        mesh.update()
        obj = bpy.data.objects.new(name, mesh)
        scene.collection.objects.link(obj)
        obj.location = (x, y, z)
        if color not in colors:
            mat = bpy.data.materials.new(name)
            mat.diffuse_color = (*color, 1)
            colors[color] = mat
        mesh.materials.append(colors[color])
        return obj

    box("Road", 0, 0, 48, 6, .1, (.1, .1, .1), -.1)
    for y in (-6, 6):
        box("Sidewalk", 0, y, 48, 6, .1, (.45, .45, .45), -.1)
    for i in range(10):
        box("Stripe", 0, -2.7 + i*.6, 4, .3, .005, (1, 1, 1))

    agents = []
    for sign in (-1, 1):
        car = box("Car", -sign*6, -sign*1.5, 4, 1.8, 1.4, (.1, .3, .9))
        agents.append((car, 2, .9, sign, 0))
    for i, x in enumerate((-1.5, -.5, .5, 1.5)):
        person = box("Walker", x, -4, .5, .5, 1.7, (.9, .5, .1))
        agents.append((person, .25, .25, 1, 1))

    # Each signal has a red and a green lamp. Both signals stop for one second.
    lamps = []
    for lane, x in enumerate((-3, 3)):
        for green, rgb in enumerate(((1, 0, 0), (0, 1, 0))):
            lamps.append((box(("Walk" if lane else "Drive") + " signal",
                              x, 3.5, .6, .6, .6, rgb, 2 + green), lane, green))

    for frame in range(1, scene.frame_end + 1):
        go = (frame > 168, frame <= 144)
        for lamp, lane, green in lamps:
            lamp.scale = (1.0 if go[lane] == green else .01,) * 3
            lamp.keyframe_insert(data_path="scale", frame=frame)
        for obj, w, h, sign, lane in agents:
            if go[lane]:
                obj.location[lane] += sign * (1.5 if lane else 5) / scene.render.fps
            obj.keyframe_insert(data_path="location", frame=frame)
            if not go[lane] and abs(obj.location[lane]) < (3+h if lane else 2+w):
                raise ValueError(f"Occupied crossing during stop at frame {frame}")
        for a, b in combinations(agents, 2):
            delta = a[0].location - b[0].location
            if abs(delta.x) < a[1]+b[1] and abs(delta.y) < a[2]+b[2]:
                raise ValueError(f"Overlap at frame {frame}")
    for obj, w, h, sign, lane in agents:
        if sign * obj.location[lane] <= (3+h if lane else 2+w):
            raise ValueError(f"Incomplete route: {obj.name}")
    scene.frame_set(1)
    print(f"Validated {len(agents)} routes over {scene.frame_end} frames: {scene.name}")
    return scene


if __name__ == "__main__":
    build()
