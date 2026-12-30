import json

W = "6.28318"  # 1 full gait cycle (2 steps) per second -> seamless loops

def flow(v):
    if isinstance(v, str): return json.dumps(v)
    if isinstance(v, bool): return "true" if v else "false"
    if isinstance(v, (int, float)): return repr(v)
    if isinstance(v, list): return "[" + ", ".join(flow(x) for x in v) + "]"
    if isinstance(v, dict): return "{" + ", ".join(f"{json.dumps(k)}: {flow(val)}" for k, val in v.items()) + "}"
    return json.dumps(str(v))

def emit(v, ind=0):
    pad = " " * ind
    if isinstance(v, dict):
        lines = []
        for k, val in v.items():
            if isinstance(val, (dict, list)) and len(val) > 0 and not all(isinstance(x, (int, float)) for x in val):
                lines.append(f"{pad}{k}:")
                lines.extend(emit(val, ind + 2))
            else:
                lines.append(f"{pad}{k}: {flow(val)}")
        return lines
    if isinstance(v, list):
        lines = []
        for item in v:
            if isinstance(item, (dict, list)):
                sub = emit(item, ind + 2)
                lines.append(pad + "- " + sub[0][ind + 2:])
                lines.extend(sub[1:])
            else:
                lines.append(f"{pad}- {flow(item)}")
        return lines
    return [pad + flow(v)]

def anim(prop, expr=None, dur="8s"):
    a = {"property": prop, "start": "0s", "duration": dur}
    if expr is not None: a["expression"] = expr
    return a

def line_obj(cid, length, width, color, end=None):
    ex, ey = end if end else (0, length)
    return {"id": cid, "type": "line", "vertices": [[0, 0], [ex, ey]], "size": [abs(ex), ey],
            "style": {"stroke": color, "stroke_width": width, "cap": "round"}}

def leg(gid, x, phase, cfg):
    L1, L2 = cfg["leg1"], cfg["leg2"]
    amp = cfg["thigh_amp"]
    thigh_rot = f"{amp}*sin(time*{W} + {phase})"
    knee_rot = f"max(-42, {-cfg['knee_base']} - {cfg['knee_amp']}*pow(max(0, sin(time*{W} + {phase} - 1.15)), 1.5))"
    foot_rot = (f"-({amp}*sin(time*{W} + {phase}) + {-cfg['knee_base']} - {cfg['knee_amp']}*sin(time*{W} + {phase} - 1.15))"
                f" + 13*sin(time*{W} + {phase} - 2.1)")
    foot = {"id": gid + "_foot", "type": "group", "position": [0, L2], "anchor": "top-center",
            "animations": [anim("rotation", foot_rot)],
            "children": [line_obj(gid + "_foot_line", 3, cfg["foot_w"], cfg["foot_color"], end=(cfg["foot_len"], 3))]}
    shin = {"id": gid + "_shin", "type": "group", "position": [0, L1], "anchor": "top-center",
            "animations": [anim("rotation", knee_rot)],
            "children": [line_obj(gid + "_shin_line", L2, cfg["leg_w"] - 1, cfg["pants"]), foot]}
    return {"id": gid, "type": "group", "position": [x, 3], "anchor": "top-center",
            "animations": [anim("rotation", thigh_rot)],
            "children": [line_obj(gid + "_thigh_line", L1, cfg["leg_w"], cfg["pants"]), shin]}

def arm(gid, x, y, phase, cfg):
    fore = {"id": gid + "_fore", "type": "group", "position": [0, cfg["arm1"]], "anchor": "top-center",
            "animations": [anim("rotation", f"{-cfg['elbow']} + 8*sin(time*{W} + {phase} + 0.7)")],
            "children": [line_obj(gid + "_fore_line", cfg["arm2"], cfg["arm_w"] - 1, cfg["skin"]),
                         {"id": gid + "_hand", "type": "circle", "anchor": "center", "position": [0, cfg["arm2"] + 2],
                          "size": [cfg["hand"], cfg["hand"]], "style": {"fill": cfg["skin"]}}]}
    return {"id": gid, "type": "group", "position": [x, y], "anchor": "top-center",
            "animations": [anim("rotation", f"{cfg['arm_amp']}*sin(time*{W} + {phase})")],
            "children": [line_obj(gid + "_upper_line", cfg["arm1"], cfg["arm_w"], cfg["sleeve"]), fore]}

def fat_man():
    cfg = {"leg1": 44, "leg2": 42, "thigh_amp": 26, "knee_base": 10, "knee_amp": 22,
           "foot_w": 10, "foot_len": 17, "foot_color": "#8a5a33", "leg_w": 17,
           "pants": "#f3ead8", "arm1": 36, "arm2": 34, "arm_w": 13, "arm_amp": 16,
           "elbow": 26, "hand": 13, "skin": "#e8b28a", "sleeve": "#e86a92"}
    phase = "0"
    lean = f"7 + 2*sin(time*{W} + {phase})"
    head = {"id": "motu_head_g", "type": "group", "position": [4, -86],
            "animations": [anim("rotation", f"-5 - 2*sin(time*{W} + {phase} + 0.5)")],
            "children": [
                {"id": "m_neck", "type": "rect", "position": [-7, -4], "size": [15, 16], "style": {"fill": cfg["skin"]}},
                {"id": "m_head", "type": "circle", "anchor": "center", "position": [3, -26], "size": [52, 52], "style": {"fill": cfg["skin"]}},
                {"id": "m_nose", "type": "circle", "anchor": "center", "position": [26, -22], "size": [13, 13], "style": {"fill": "#dda87c"}},
                {"id": "m_eye", "type": "circle", "anchor": "center", "position": [18, -31], "size": [6, 6], "style": {"fill": "#26303f"}},
                {"id": "m_brow", "type": "rect", "position": [10, -39], "size": [14, 4], "rotation": -12, "style": {"fill": "#26303f"}},
                {"id": "m_mo1", "type": "ellipse", "anchor": "center", "position": [17, -13], "size": [27, 9], "rotation": -14, "style": {"fill": "#26303f"}},
                {"id": "m_mo2", "type": "ellipse", "anchor": "center", "position": [24, -10], "size": [20, 8], "rotation": 16, "style": {"fill": "#26303f"}},
                {"id": "m_tuft1", "type": "circle", "anchor": "center", "position": [-14, -44], "size": [11, 9], "style": {"fill": "#26303f"}},
                {"id": "m_tuft2", "type": "circle", "anchor": "center", "position": [-5, -49], "size": [12, 10], "style": {"fill": "#26303f"}},
                {"id": "m_tuft3", "type": "circle", "anchor": "center", "position": [-20, -36], "size": [9, 12], "style": {"fill": "#26303f"}},
                {"id": "m_shine", "type": "ellipse", "anchor": "center", "position": [-6, -38], "size": [18, 9], "rotation": -24, "style": {"fill": "rgba(255,255,255,0.35)"}},
            ]}
    torso_children = [
        leg("m_leg_far", 5, "3.14159", cfg),
        {"id": "m_kurta", "type": "rounded-rect", "position": [-31, -92], "size": [62, 98], "corner_radius": 24, "style": {"fill": "#f6f1e7"}},
        {"id": "m_vest", "type": "rounded-rect", "position": [-32, -92], "size": [64, 62], "corner_radius": 22, "style": {"fill": "#e86a92"}},
        {"id": "m_belly", "type": "ellipse", "anchor": "center", "position": [16, -36], "size": [40, 46],
         "style": {"fill": "#ef7fa5"},
         "animations": [anim("scale", f"1 + 0.055*sin(time*12.566 - 1.3)"),
                        anim("y", f"-36 + 2.6*sin(time*12.566 - 1.3)")]},
        {"id": "m_btn1", "type": "circle", "anchor": "center", "position": [20, -58], "size": [6, 6], "style": {"fill": "#7a2b47"}},
        {"id": "m_btn2", "type": "circle", "anchor": "center", "position": [23, -44], "size": [6, 6], "style": {"fill": "#7a2b47"}},
        head,
    ]
    torso = {"id": "m_torso", "type": "group", "position": [0, 0],
             "animations": [anim("rotation", lean)], "children": torso_children}
    return {"id": "motu", "type": "group", "position": [330, 336], "anchor": "top-left",
            "animations": [anim("y", f"336 - {cfg_bob(cfg)}*abs(sin(time*{W} + 0.35))"),
                           anim("rotation", f"2.6*sin(time*{W} + {phase})")],
            "children": [arm("m_arm_far", -14, -74, "0", cfg), torso,
                         leg("m_leg_near", -4, "0", cfg),
                         arm("m_arm_near", 13, -76, "3.14159", cfg)]}

def cfg_bob(cfg):
    return "6.5"

def thin_man():
    cfg = {"leg1": 58, "leg2": 56, "thigh_amp": 34, "knee_base": 12, "knee_amp": 27,
           "foot_w": 8, "foot_len": 17, "foot_color": "#6b4a2b", "leg_w": 9,
           "pants": "#4a6fa5", "arm1": 42, "arm2": 40, "arm_w": 7, "arm_amp": 30,
           "elbow": 18, "hand": 9, "skin": "#eec39e", "sleeve": "#f7d774"}
    phase = "0.4"
    lean = f"4 + 2.5*sin(time*{W} + {phase})"
    head = {"id": "p_head_g", "type": "group", "position": [2, -96],
            "animations": [anim("rotation", f"-3 - 2.4*sin(time*{W} + {phase} + 0.5)")],
            "children": [
                {"id": "p_neck", "type": "rect", "position": [-4, -16], "size": [9, 20], "style": {"fill": cfg["skin"]}},
                {"id": "p_head", "type": "ellipse", "anchor": "center", "position": [3, -34], "size": [32, 46], "style": {"fill": cfg["skin"]}},
                {"id": "p_nose", "type": "ellipse", "anchor": "center", "position": [19, -31], "size": [17, 8], "rotation": 24, "style": {"fill": "#dda87c"}},
                {"id": "p_eye", "type": "circle", "anchor": "center", "position": [12, -39], "size": [5, 5], "style": {"fill": "#26303f"}},
                {"id": "p_glass", "type": "circle", "anchor": "center", "position": [12, -39], "size": [15, 15],
                 "style": {"stroke": "#26303f", "stroke_width": 2}},
                {"id": "p_temple", "type": "line", "vertices": [[3, -42], [-8, -44]], "size": [11, 2], "style": {"stroke": "#26303f", "stroke_width": 2}},
                {"id": "p_mouth", "type": "ellipse", "anchor": "center", "position": [13, -19], "size": [12, 5], "rotation": 10, "style": {"fill": "#8a5a44"}},
                {"id": "p_hair1", "type": "circle", "anchor": "center", "position": [-11, -48], "size": [9, 8], "style": {"fill": "#26303f"}},
                {"id": "p_hair2", "type": "circle", "anchor": "center", "position": [-13, -38], "size": [8, 11], "style": {"fill": "#26303f"}},
                {"id": "p_shine", "type": "ellipse", "anchor": "center", "position": [-4, -50], "size": [15, 8], "rotation": -20, "style": {"fill": "rgba(255,255,255,0.4)"}},
            ]}
    torso_children = [
        leg("p_leg_far", 3, "3.54159", cfg),
        {"id": "p_shirt", "type": "rounded-rect", "position": [-12, -98], "size": [25, 102], "corner_radius": 10, "style": {"fill": "#f7d774"}},
        {"id": "p_collar", "type": "rect", "position": [-11, -98], "size": [23, 12], "style": {"fill": "#eec95e"}},
        head,
    ]
    torso = {"id": "p_torso", "type": "group", "position": [0, 0],
             "animations": [anim("rotation", lean)], "children": torso_children}
    return {"id": "patlu", "type": "group", "position": [548, 324], "scale": 0.94,
            "animations": [anim("y", f"324 - 4*abs(sin(time*{W} + 0.75))"),
                           anim("rotation", f"1.6*sin(time*{W} + {phase})")],
            "children": [arm("p_arm_far", -6, -88, "0.4", cfg), torso,
                         leg("p_leg_near", -2, "0.4", cfg),
                         arm("p_arm_near", 6, -90, "3.54159", cfg)]}

clouds = []
for i in range(4):
    clouds.append({"id": f"cloud{i}", "type": "group", "position": [0, 30 + (i * 41) % 95],
                   "animations": [anim("x", f"900 - mod(time*31.25 + {i * 250}, 1000)")],
                   "children": [
                       {"id": f"cloud{i}a", "type": "ellipse", "anchor": "center", "position": [0, 0], "size": [92, 27], "style": {"fill": "rgba(255,255,255,0.8)"}},
                       {"id": f"cloud{i}b", "type": "circle", "anchor": "center", "position": [-26, -9], "size": [40, 40], "style": {"fill": "rgba(255,255,255,0.8)"}},
                       {"id": f"cloud{i}c", "type": "circle", "anchor": "center", "position": [28, -7], "size": [34, 34], "style": {"fill": "rgba(255,255,255,0.8)"}}]})

buildings = []
for i in range(6):
    hgt = 120 + (i * 53) % 90
    col = ["#7d9bbd", "#8aa7a0", "#a08bb5", "#7d9bbd", "#8aa7a0", "#a08bb5"][i]
    buildings.append({"id": f"bld{i}", "type": "group", "position": [0, 0],
                      "animations": [anim("x", f"980 - mod(time*70 + {i * 280}, 1680)")],
                      "children": [
                          {"id": f"bld{i}body", "type": "rect", "position": [0, 432 - hgt], "size": [150, hgt], "style": {"fill": col}},
                          {"id": f"bld{i}roof", "type": "rect", "position": [-6, 424 - hgt], "size": [162, 12], "style": {"fill": "#5d4a6b"}},
                          {"id": f"bld{i}w1", "type": "rect", "position": [22, 456 - hgt], "size": [18, 24], "style": {"fill": "#e8f4ff"}},
                          {"id": f"bld{i}w2", "type": "rect", "position": [66, 456 - hgt], "size": [18, 24], "style": {"fill": "#e8f4ff"}},
                          {"id": f"bld{i}w3", "type": "rect", "position": [110, 456 - hgt], "size": [18, 24], "style": {"fill": "#ffe9a8"}}]})

posts = []
for i in range(4):
    posts.append({"id": f"post{i}", "type": "group", "position": [0, 0],
                  "animations": [anim("x", f"980 - mod(time*180 + {180 + i * 360}, 1440)")],
                  "children": [
                      {"id": f"post{i}p", "type": "rect", "position": [0, 352], "size": [7, 82], "style": {"fill": "#31435f"}},
                      {"id": f"post{i}l", "type": "circle", "anchor": "center", "position": [3, 346], "size": [13, 13], "style": {"fill": "#ffd166"}}]})

dashes = [{"id": f"dash{i}", "type": "rect", "position": [0, 452], "size": [42, 6], "style": {"fill": "#f3e9c8"},
           "animations": [anim("x", f"980 - mod(time*180 + {i * 180}, 1440)")]} for i in range(8)]

doc = {
    "schema": "motionrust/v1", "validation": "strict",
    "project": {"name": "Motu Patlu Walking - MotionBoood",
                "settings": {"width": 854, "height": 480, "fps": 30, "duration": "8s", "background": "#8ec9e8",
                             "color": {"palette": {"ink": "#12212f"}}}},
    "compositions": [{"id": "main", "duration": "8s", "background": "#8ec9e8", "layers": [
        {"id": "sky", "objects": [
            {"id": "sky_grad", "type": "rect", "position": [0, 0], "size": [854, 480],
             "style": {"gradient": {"type": "linear", "from": [0, 0], "to": [0, 480], "stops": [
                 {"offset": 0.0, "color": "#6db3e8"}, {"offset": 0.65, "color": "#a8d4f0"}, {"offset": 1.0, "color": "#d9eefb"}]}}},
            {"id": "sun", "type": "circle", "anchor": "center", "position": [752, 62], "size": [52, 52],
             "style": {"gradient": {"type": "radial", "center": ["42%", "42%"], "radius": "55%", "stops": [
                 {"offset": 0.0, "color": "#fff3c4"}, {"offset": 1.0, "color": "#ffb703"}]}}},
        ] + clouds},
        {"id": "bg_far", "objects": buildings},
        {"id": "ground", "objects": [
            {"id": "ground_band", "type": "rect", "position": [0, 432], "size": [854, 48], "style": {"fill": "#5d8a68"}},
            {"id": "road", "type": "rect", "position": [0, 432], "size": [854, 30], "style": {"fill": "#8d8574"}},
        ] + posts + dashes + [
            {"id": "m_shadow", "type": "ellipse", "anchor": "center", "position": [330, 438], "size": [104, 13],
             "style": {"fill": "rgba(20, 30, 20, 0.32)"},
             "animations": [anim("scale", f"1 - 0.12*abs(sin(time*{W} + 0.35))")]},
            {"id": "p_shadow", "type": "ellipse", "anchor": "center", "position": [548, 438], "size": [76, 11],
             "style": {"fill": "rgba(20, 30, 20, 0.32)"},
             "animations": [anim("scale", f"1 - 0.12*abs(sin(time*{W} + 0.75))")]},
        ]},
        {"id": "duo", "objects": [thin_man(), fat_man()]},
        {"id": "hud", "objects": [
            {"id": "title", "type": "text", "text": "MOTU PATLU", "position": [28, 20],
             "text_reveal": {"mode": "characters", "start": "0.2s", "duration": "1.1s"},
             "style": {"font_size": 30, "color": "#12212f", "letter_spacing": 3}},
            {"id": "sub", "type": "text", "text": "WALKING DUO · PROCEDURAL GAIT · BLOOD ENGINE", "position": [28, 58],
             "style": {"font_size": 12, "color": "#2c4a63", "letter_spacing": 2},
             "animations": [{"preset": "fade-in", "start": "0.8s", "duration": "1s"}]},
        ]},
    ]}],
}

open("examples/motu-patlu/video.yaml", "w").write("\n".join(emit(doc)) + "\n")
print("written examples/motu-patlu/video.yaml")
