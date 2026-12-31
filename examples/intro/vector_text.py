#!/usr/bin/env python3
"""Convert MotionScript `text` objects into crisp vector `path` objects using TTF outlines.

MotionBlood's built-in text renderer uses an 8x8 bitmap font; for display-quality
launch films we convert headlines/copy to SVG paths with fontTools and let the
engine rasterize them as vector shapes. Re-run after editing text in video.yaml:

    python3 vectorize.py video.yaml
"""
import copy, os, yaml
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

ROOT = os.path.dirname(os.path.abspath(__file__))
FONTDIR = os.path.join(ROOT, "..", "showcase", "assets", "fonts")
FONTS = {
    "display": os.path.join(ROOT, "..", "3d-solar-system", "assets", "DejaVuSans-Bold.ttf"),
    "body": os.path.join(FONTDIR, "SpaceGrotesk-Medium.ttf"),
    "mono": os.path.join(FONTDIR, "SpaceMono-Regular.ttf"),
    "monobold": os.path.join(FONTDIR, "SpaceMono-Bold.ttf"),
}
_CACHE = {}

def load_font(kind):
    if kind not in _CACHE:
        tt = TTFont(FONTS[kind])
        _CACHE[kind] = {
            "tt": tt,
            "glyphs": tt.getGlyphSet(),
            "cmap": tt.getBestCmap(),
            "upem": tt["head"].unitsPerEm,
            "hmtx": tt["hmtx"],
        }
    return _CACHE[kind]

def _font_for(oid, text, size):
    if oid in ("h1", "h2", "h3", "h4", "word", "word_shadow", "main_label", "t1", "ft", "at", "c2reveal"):
        return "display"
    if oid in ("kicker", "meta", "tag", "t2", "asub", "out_cap", "tagline") or (text and text.isupper() and len(text) < 40):
        return "monobold" if oid in ("kicker", "meta", "tag") else "body"
    if oid in ("code_lines", "code_title", "cmd", "cmd1", "cmd2", "url", "arrow", "arr1", "arr2"):
        return "mono" if oid in ("code_lines", "cmd", "code_title") else "monobold"
    return "body"

def _layout(font, text, size, letter_spacing):
    """Returns list of (glyph_name, cursor_x, baseline_y, line) and total bbox metrics."""
    upem = font["upem"]; sc = size / upem
    lines = text.split("\n")
    layout = []
    line_widths = []
    for li, line in enumerate(lines):
        cx = 0.0
        for ch in line:
            gname = font["cmap"].get(ord(ch), font["cmap"].get(ord(" "), ".notdef"))
            adv = font["hmtx"][gname][0] * sc
            layout.append((gname, cx, li, ch))
            cx += adv + letter_spacing
        line_widths.append(max(0.0, cx - letter_spacing) if line else 0.0)
    return layout, line_widths

def text_to_path(text, kind, size, letter_spacing=0.0, line_height=1.2, max_width=None):
    font = load_font(kind)
    # auto-fit to max_width
    if max_width:
        for _ in range(8):
            _, lws = _layout(font, text, size, letter_spacing)
            w = max(lws) if lws else 0.0
            if w <= max_width or size <= 6: break
            size = size * (max_width / w) * 0.99
    layout, line_widths = _layout(font, text, size, letter_spacing)
    lines = text.split("\n")
    line_adv = size * line_height
    sc = size / font["upem"]
    # first pass bounds in screen coords (flip y)
    minx = 1e18; miny = 1e18; maxx = -1e18; maxy = -1e18
    for gname, cx, li, ch in layout:
        if ch == " ": continue
        bp = BoundsPen(font["glyphs"])
        tp = TransformPen(bp, (sc, 0, 0, -sc, cx, li * line_adv))
        font["glyphs"][gname].draw(tp)
        if bp.bounds:
            x0, y0, x1, y1 = bp.bounds
            minx = min(minx, x0); maxx = max(maxx, x1)
            miny = min(miny, y0); maxy = max(maxy, y1)
    if minx > maxx:
        return "M 0 0", 0.0, 0.0, 0.0
    w = maxx - minx; h = maxy - miny
    # second pass path normalized to (0,0)-(w,h)
    path_parts = []
    for gname, cx, li, ch in layout:
        if ch == " ": continue
        sp = SVGPathPen(font["glyphs"], ntos=lambda v: ("%.2f" % v).rstrip("0").rstrip("."))
        tp = TransformPen(sp, (sc, 0, 0, -sc, cx - minx, li * line_adv - miny))
        font["glyphs"][gname].draw(tp)
        d = sp.getCommands()
        if d: path_parts.append(d)
    return " ".join(path_parts), w, h, size

def resolve_color(c, palette):
    if not c: return "#f8fafc"
    if isinstance(c, str) and c.startswith("$"):
        v = palette.get(c[1:], "#f8fafc")
        return v
    return c

def vectorize_project(doc):
    palette = doc["project"]["settings"].get("color", {}).get("palette", {}) or {}
    # heuristic font choice + max widths per context
    for comp in doc["compositions"]:
        new_layers_objs = []
        for layer in comp["layers"]:
            objs = []
            for o in layer.get("objects", []):
                if o.get("type") != "text":
                    objs.append(o); continue
                oid = o.get("id", "")
                text = o.get("text", "")
                st = o.get("style", {}) or {}
                size = float(st.get("font_size", 20))
                ls = float(st.get("letter_spacing", 0))
                lh = float(st.get("line_height", 1.2))
                color = resolve_color(st.get("color", "#f8fafc"), palette)
                kind = _font_for(oid, text, size)
                max_w = None
                if comp["id"] == "features" and oid in ("c1t", "c2t", "c3t", "c4t", "c1s", "c2s", "c3s", "c4s"):
                    max_w = 470
                if comp["id"] == "features" and oid == "ft": max_w = 1120
                if comp["id"] == "hook" and oid in ("h1", "h2", "h3", "h4"): max_w = 1100
                if comp["id"] == "what" and oid in ("t1", "t2"): max_w = 1050
                if comp["id"] == "what" and oid == "code_lines": max_w = 465
                if comp["id"] == "what" and oid == "code_title": max_w = 300
                if comp["id"] == "agents" and oid in ("cmd1", "cmd2"): max_w = 800
                if comp["id"] == "agents" and oid == "at": max_w = 1100
                if comp["id"] == "agents" and oid == "tag": max_w = 1100
                if comp["id"] == "cta" and oid in ("word", "word_shadow"): max_w = 1120
                if comp["id"] == "cta" and oid == "tagline": max_w = 1000
                if comp["id"] == "cta" and oid == "meta": max_w = 1100
                if comp["id"] == "cta" and oid == "cmd": max_w = 760
                if comp["id"] == "cta" and oid == "url": max_w = 1050
                if comp["id"] == "main": max_w = 1000
                # Split word-reveal taglines / char-reveal words for stagger
                if oid == "tagline":
                    words = text.split(" ")
                    # compute each word width at final size
                    kind_w = "body"
                    req = size
                    total_measure = 0
                    # measure natural widths
                    parts = []
                    for wi, wrd in enumerate(words):
                        path_d, w, h, fs = text_to_path(wrd, kind_w, req, ls, lh)
                        parts.append((wrd, path_d, w, h, fs))
                        total_measure += w + 24
                    scale_fix = min(1.0, 1050.0 / max(total_measure, 1))
                    x_cursor = 640.0 - total_measure * scale_fix / 2.0
                    for wi, (wrd, path_d, w, h, fs) in enumerate(parts):
                        # regenerate at scaled size
                        fsize = fs * scale_fix
                        path_d, w, h, fsize = text_to_path(wrd, kind_w, fsize, ls, lh)
                        objs.append({
                            "id": f"tagline_w{wi}", "type": "path", "path": path_d,
                            "size": [round(w, 2), round(h, 2)], "anchor": "center",
                            "position": [round(x_cursor + w / 2.0, 2), round(363.33, 2)],
                            "style": {"fill": color},
                            "animations": [{"property": "opacity", "from": 0, "to": 1,
                                            "start": f"{0.9 + wi * 0.16:.2f}s", "duration": "0.45s", "easing": "ease-out"}],
                        })
                        x_cursor += w + 24 * scale_fix
                    continue
                if oid == "c2reveal":
                    # one path per character, staggered reveal
                    chars = list(text)
                    # measure widths
                    widths = []
                    for ch in chars:
                        _, w, h, fs = text_to_path(ch, "display", size, ls, lh)
                        widths.append(w + 6)
                    total_w = sum(widths)
                    start_x = 720.0
                    for ci, ch in enumerate(chars):
                        path_d, w, h, fs = text_to_path(ch, "display", size, ls, lh)
                        cx = start_x + sum(widths[:ci]) + w / 2.0 + ci * 6
                        anims = []
                        t0 = 1.25 + ci * 0.13
                        anims.append({"property": "opacity", "from": 0, "to": 1, "start": f"{t0:.2f}s", "duration": "0.3s", "easing": "ease-out"})
                        if oid == "c2reveal":
                            anims.append({"property": "y", "from": round(195.0, 2), "to": round(195.0, 2), "start": f"{t0:.2f}s", "duration": "0.4s"})
                        objs.append({
                            "id": f"c2reveal_{ci}", "type": "path", "path": path_d,
                            "size": [round(w, 2), round(h, 2)], "anchor": "center",
                            "position": [round(cx, 2), round(195.0, 2)],
                            "style": {"fill": color},
                            "animations": anims,
                        })
                    continue
                # normal whole-text vector path
                path_d, w, h, fsize = text_to_path(text, kind, size, ls, lh, max_w)
                base_pos = o.get("position", [0, 0])
                anchor = o.get("anchor", "top-left")
                new_obj = {
                    "id": oid, "type": "path", "path": path_d,
                    "size": [round(w, 2), round(h, 2)],
                    "position": [round(float(base_pos[0]), 2), round(float(base_pos[1]), 2)],
                    "style": {"fill": color},
                }
                if anchor:
                    new_obj["anchor"] = anchor
                if "opacity" in o:
                    new_obj["opacity"] = o["opacity"]
                if "animations" in o:
                    new_obj["animations"] = copy.deepcopy(o["animations"])
                # text_reveal on cmd1/cmd2 -> slide-in + fade-in
                if "text_reveal" in o:
                    tr = o["text_reveal"]
                    st_s = tr.get("start", "0s")
                    new_obj["animations"] = [
                        {"property": "opacity", "from": 0, "to": 1, "start": st_s, "duration": "0.45s", "easing": "ease-out"},
                        {"preset": "slide-in-right", "start": st_s, "duration": "0.5s", "amount": 26, "easing": "ease-out"},
                    ]
                # adjust animation amounts for shorter vector text widths? keep
                objs.append(new_obj)
            layer["objects"] = objs
    return doc

if __name__ == "__main__":
    import sys
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "video.yaml")
    tmp = src + ".tmp"
    d = yaml.safe_load(open(src))
    d = vectorize_project(d)
    yaml.safe_dump(d, open(tmp, "w"), sort_keys=False, width=160)
    os.replace(tmp, src)
    print("vectorized", src)
