"""One atlas per action. Open the scene in Godot 4.8, or use the sheets and JSON."""

from __future__ import annotations

import json
import math
import shutil
from pathlib import Path

from PIL import Image

from .brush import integer
from .drawing import Drawing, PIXEL_BUDGET
from .files import publish
from .vault import write_json


def _grid(doc, columns):
    if columns is None:
        # Prefer compact, near-square sheets, with a small penalty for wasted cells.
        choices = range(1, min(8192 // doc.width, doc.count) + 1)

        def cost(n):
            rows = math.ceil(doc.count / n)
            return max(n * doc.width, rows * doc.height), rows * n - doc.count

        columns = min(choices, key=cost)
    cols = min(doc.count, integer(columns, 1, 8192, label="columns"))
    rows = math.ceil(doc.count / cols)
    w, h = cols * doc.width, rows * doc.height
    if max(w, h) > 8192 or w * h > PIXEL_BUDGET:
        raise ValueError(f"{doc.clip} needs a {w} × {h} atlas. Change columns or split the action.")
    return cols, rows


def _atlas(doc, root, columns):
    cols, rows = _grid(doc, columns)
    w, h = doc.size
    frames = doc.info()["frames"]
    start_ms = 0
    for i, frame in enumerate(frames):
        frame["rect"] = [(i % cols) * w, (i // cols) * h, w, h]
        frame["at_ms"] = start_ms
        start_ms += frame["ms"]
    sheets = {}
    for role, suffix in (("paint", ""), ("normal", ".normal"), ("specular", ".specular")):
        if not any(layer.role == role for layer in doc.layers):
            continue
        page = Image.new("RGBA", (cols * w, rows * h))
        for i, frame in enumerate(frames):
            page.paste(doc.flatten(i, role), tuple(frame["rect"][:2]))
        name = f"{doc.clip}{suffix}.png"
        page.save(root / name)
        sheets[role] = name
    return dict(
        clip=doc.clip,
        size=list(doc.size),
        pivot=list(doc.pivot),
        loop=doc.loop,
        duration_ms=start_ms,
        frames=frames,
        sheets=sheets,
        columns=cols,
        rows=rows,
        source=doc.fingerprint(),
    )


def _bounds(drawings):
    # All clips share the node origin, including when a sweep needs a larger canvas.
    pivot = [max(doc.pivot[i] for doc in drawings) for i in range(2)]
    size = [pivot[i] + max(doc.size[i] - doc.pivot[i] for doc in drawings) for i in range(2)]
    return pivot, size


def export(drawings, folder, *, columns=None, godot=True, palette=None):
    """Export independent actions with a common registration, always to a new directory."""
    if isinstance(drawings, Drawing):
        drawings = [drawings]
    else:
        drawings = list(drawings)
    if not drawings:
        raise ValueError("Provide at least one drawing")
    for doc in drawings:
        doc.validate()
    if len({doc.clip for doc in drawings}) != len(drawings):
        raise ValueError("Each clip needs its own name")
    pivot, size = _bounds(drawings)
    with publish(folder) as root:
        clips = {doc.clip: _atlas(doc, root, columns) for doc in drawings}
        pack = dict(schema=1, pivot=pivot, size=size, initial=drawings[0].clip, clips=clips)
        if palette is not None:
            palette.strip(sorted_keys=True).save(root / "palette.keys.png")
            pack["palette"] = {"file": "palette.keys.png", "keys": 1 + palette.last}
            if godot:
                shader = Path(__file__).parent / "addons/wet_pixels/palette.gdshader"
                shutil.copyfile(shader, root / "palette.gdshader")
        write_json(root / "actor.json", pack, expected=None)
        if godot:
            _write_native(root, pack)
    return pack


def _write_native(root: Path, pack):
    external, resources, actions = [], [], []
    for ci, data in enumerate(pack["clips"].values()):
        maps = {}
        for role, name in data["sheets"].items():
            ref = f"{len(external) + 1}_{role}"
            external.append(f'[ext_resource type="Texture2D" path="{name}" id="{ref}"]')
            maps[role] = f'ExtResource("{ref}")'
        atlas = maps["paint"]
        if len(maps) > 1:
            props = [
                f'[sub_resource type="CanvasTexture" id="CanvasTexture_{ci}"]',
                f"diffuse_texture = {atlas}",
            ]
            for role in ("normal", "specular"):
                if role in maps:
                    props.append(f"{role}_texture = {maps[role]}")
            resources.append("\n".join(props))
            atlas = f'SubResource("CanvasTexture_{ci}")'

        pad = [p - a for p, a in zip(pack["pivot"], data["pivot"])]
        pad += [n - m for n, m in zip(pack["size"], data["size"])]
        dx, dy, dw, dh = pad
        frames = []
        unit = math.gcd(*(row["ms"] for row in data["frames"]))
        for i, row in enumerate(data["frames"]):
            x, y, w, h = row["rect"]
            ref = f"AtlasTexture_{ci}_{i}"
            props = [
                f'[sub_resource type="AtlasTexture" id="{ref}"]',
                f"atlas = {atlas}",
                f"region = Rect2({x}, {y}, {w}, {h})",
                "filter_clip = true",
            ]
            if dw or dh:
                props.append(f"margin = Rect2({dx}, {dy}, {dw}, {dh})")
            resources.append("\n".join(props))
            frames.append('{"duration": %d.0, "texture": SubResource("%s")}' % (row["ms"] // unit, ref))
        actions.append(
            '{\n"frames": ['
            + ",\n".join(frames)
            + '],\n"loop": '
            + json.dumps(data["loop"])
            + ',\n"name": &"'
            + data["clip"]
            + '",\n"speed": '
            + str(1000.0 / unit)
            + "\n}"
        )
    header = f'[gd_resource type="SpriteFrames" load_steps={1 + len(external) + len(resources)} format=3]'
    content = [
        header,
        "\n".join(external),
        *resources,
        "[resource]\nanimations = [" + ", ".join(actions) + "]",
    ]
    (root / "actor.tres").write_text("\n\n".join(content) + "\n", encoding="utf-8")
    px, py = pack["pivot"]
    # Include the registration table so it still works in an exported PCK without raw JSON.
    table = json.dumps(pack, separators=(",", ":"), ensure_ascii=True)
    material, binding = "", ""
    if "palette" in pack:
        material = """[ext_resource type="Shader" path="palette.gdshader" id="2_shader"]
[ext_resource type="Texture2D" path="palette.keys.png" id="3_keys"]

[sub_resource type="ShaderMaterial" id="ShaderMaterial_keys"]
resource_local_to_scene = true
shader = ExtResource("2_shader")
shader_parameter/keys = ExtResource("3_keys")
"""
        binding = 'material = SubResource("ShaderMaterial_keys")\n'
    scene = f'''[gd_scene load_steps={5 if material else 2} format=3]

[ext_resource type="SpriteFrames" path="actor.tres" id="1_frames"]
{material}
[node name="Actor" type="AnimatedSprite2D"]
{binding}texture_filter = 1
sprite_frames = ExtResource("1_frames")
animation = &"{pack["initial"]}"
autoplay = "{pack["initial"]}"
centered = false
offset = Vector2({-px}, {-py})
metadata/wet_pixels = {table}
'''
    (root / "actor.tscn").write_text(scene, encoding="utf-8")
