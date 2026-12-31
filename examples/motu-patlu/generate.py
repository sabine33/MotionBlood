import json

W = "6.28318"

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
    fore_col = cfg.get("fore", cfg["skin"])
    fore = {"id": gid + "_fore", "type": "group", "position": [0, cfg["arm1"]], "anchor": "top-center",
            "animations": [anim("rotation", f"{-cfg['elbow']} + 8*sin(time*{W} + {phase} + 0.7)")],
            "children": [line_obj(gid + "_fore_line", cfg["arm2"], cfg["arm_w"] - 1, fore_col),
                         {"id": gid + "_hand", "type": "circle", "anchor": "center", "position": [0, cfg["arm2"] + 2],
                          "size": [cfg["hand"], cfg["hand"]], "style": {"fill": cfg["skin"]}}]}
    return {"id": gid, "type": "group", "position": [x, y], "anchor": "top-center",
            "animations": [anim("rotation", f"{cfg['arm_amp']}*sin(time*{W} + {phase})")],
            "children": [line_obj(gid + "_upper_line", cfg["arm1"], cfg["arm_w"], cfg["sleeve"]), fore]}

def eye(cid, x, y, r, iris="#3a6fd8"):
    d = r * 2
    return [
        {"id": cid + "_w", "type": "circle", "anchor": "center", "position": [x, y], "size": [d, d], "style": {"fill": "#ffffff"}},
        {"id": cid + "_i", "type": "circle", "anchor": "center", "position": [x + r * 0.35, y], "size": [r * 1.15, r * 1.15], "style": {"fill": iris}},
        {"id": cid + "_p", "type": "circle", "anchor": "center", "position": [x + r * 0.45, y], "size": [r * 0.6, r * 0.6], "style": {"fill": "#14181f"}},
        {"id": cid + "_h", "type": "circle", "anchor": "center", "position": [x + r * 0.62, y - r * 0.3], "size": [r * 0.35, r * 0.35], "style": {"fill": "#ffffff"}},
    ]

def skin_grad():
    return {"type": "radial", "center": ["38%", "34%"], "radius": "72%", "stops": [
        {"offset": 0.0, "color": "#ffd9b3"}, {"offset": 0.55, "color": "#f2b98a"}, {"offset": 1.0, "color": "#df9c68"}]}

def fat_man():
    cfg = {"leg1": 44, "leg2": 42, "thigh_amp": 26, "knee_base": 10, "knee_amp": 22,
           "foot_w": 11, "foot_len": 19, "foot_color": "#1c1c22", "leg_w": 18,
           "pants": "#f2c94c", "arm1": 36, "arm2": 34, "arm_w": 14, "arm_amp": 16,
           "elbow": 26, "hand": 13, "skin": "#f2b98a", "sleeve": "#d92c2c", "fore": "#d92c2c"}
    phase = "0"
    lean = f"7 + 2*sin(time*{W} + {phase})"
    head_children = [
        {"id": "m_tuft", "type": "path", "path": "M -20 -40 L -40 -48 L -33 -32 L -46 -34 L -35 -20 L -24 -26 Z", "style": {"fill": "#26303f"}},
        {"id": "m_neck", "type": "rect", "position": [-8, -6], "size": [17, 18], "style": {"fill": "#e8a878"}},
        {"id": "m_head", "type": "circle", "anchor": "center", "position": [3, -26], "size": [54, 54],
         "style": {"gradient": skin_grad()}},
        {"id": "m_ear", "type": "circle", "anchor": "center", "position": [-8, -22], "size": [12, 12], "style": {"fill": "#e8a878"}},
        {"id": "m_cheek", "type": "ellipse", "anchor": "center", "position": [16, -14], "size": [15, 10], "style": {"fill": "rgba(255,110,90,0.32)"}},
        {"id": "m_nose", "type": "circle", "anchor": "center", "position": [27, -21], "size": [14, 13], "style": {"fill": "#eda06e"}},
        {"id": "m_nostril", "type": "circle", "anchor": "center", "position": [31, -18], "size": [4, 3], "style": {"fill": "#b97a4e"}},
    ] + eye("m_eye1", 14, -31, 7.5) + eye("m_eye2", 27, -30, 7) + [
        {"id": "m_brow1", "type": "rounded-rect", "position": [6, -42], "size": [15, 5], "corner_radius": 2, "rotation": -14, "style": {"fill": "#26303f"}},
        {"id": "m_brow2", "type": "rounded-rect", "position": [20, -41], "size": [14, 5], "corner_radius": 2, "rotation": -8, "style": {"fill": "#26303f"}},
        {"id": "m_mo", "type": "path", "path": "M2 -16 Q13 -24 24 -18 Q33 -13 28 -8 Q19 -4 10 -8 Q2 -11 2 -16 Z", "style": {"fill": "#1e242e"}},
        {"id": "m_moc1", "type": "circle", "anchor": "center", "position": [4, -15], "size": [7, 7], "style": {"fill": "#1e242e"}},
        {"id": "m_moc2", "type": "circle", "anchor": "center", "position": [29, -12], "size": [7, 7], "style": {"fill": "#1e242e"}},
        {"id": "m_shine", "type": "ellipse", "anchor": "center", "position": [-7, -42], "size": [20, 10], "rotation": -24, "style": {"fill": "rgba(255,255,255,0.4)"}},
    ]
    head = {"id": "motu_head_g", "type": "group", "position": [4, -88],
            "animations": [anim("rotation", f"-5 - 2*sin(time*{W} + {phase} + 0.5)")],
            "children": head_children}
    torso_children = [
        leg("m_leg_far", 5, "3.14159", cfg),
        {"id": "m_kurta", "type": "rounded-rect", "position": [-37, -98], "size": [74, 106], "corner_radius": 30,
         "style": {"gradient": {"type": "linear", "from": [0, 0], "to": [0, 106], "stops": [
             {"offset": 0.0, "color": "#ef4438"}, {"offset": 1.0, "color": "#c62f31"}]}}},
        {"id": "m_belly_shade", "type": "ellipse", "anchor": "center", "position": [10, -28], "size": [58, 34],
         "style": {"fill": "rgba(255,120,95,0.5)"},
         "animations": [anim("scale", f"1 + 0.05*sin(time*12.566 - 1.3)")]},
        {"id": "m_belly_shadow", "type": "ellipse", "anchor": "center", "position": [2, -4], "size": [60, 18],
         "style": {"fill": "rgba(120,20,20,0.28)"}},
        {"id": "m_vest", "type": "path", "path": "M2 -96 L32 -96 L38 -38 L10 -30 Z", "style": {"fill": "#232c4f"}},
        {"id": "m_vest_edge", "type": "path", "path": "M2 -96 L10 -94 L16 -34 L10 -30 Z", "style": {"fill": "#31406e"}},
        {"id": "m_btn", "type": "circle", "anchor": "center", "position": [22, -66], "size": [7, 7], "style": {"fill": "#f8fafc"}},
        head,
    ]
    torso = {"id": "m_torso", "type": "group", "position": [0, 0],
             "animations": [anim("rotation", lean)], "children": torso_children}
    return {"id": "motu", "type": "group", "position": [330, 336],
            "animations": [anim("y", f"336 - 6.5*abs(sin(time*{W} + 0.35))"),
                           anim("rotation", f"2.6*sin(time*{W} + {phase})")],
            "children": [arm("m_arm_far", -16, -76, "0", cfg), torso,
                         leg("m_leg_near", -4, "0", cfg),
                         arm("m_arm_near", 15, -78, "3.14159", cfg)]}

def thin_man():
    cfg = {"leg1": 58, "leg2": 56, "thigh_amp": 34, "knee_base": 12, "knee_amp": 27,
           "foot_w": 10, "foot_len": 18, "foot_color": "#1c1c22", "leg_w": 9,
           "pants": "#e89b5a", "arm1": 42, "arm2": 40, "arm_w": 8, "arm_amp": 30,
           "elbow": 18, "hand": 9, "skin": "#f2b98a", "sleeve": "#d8d84a"}
    phase = "0.4"
    lean = f"4 + 2.5*sin(time*{W} + {phase})"
    head_children = [
        {"id": "p_neck", "type": "rect", "position": [-4, -18], "size": [10, 22], "style": {"fill": "#e8a878"}},
        {"id": "p_head", "type": "ellipse", "anchor": "center", "position": [3, -36], "size": [36, 54],
         "style": {"gradient": skin_grad()}},
        {"id": "p_ear", "type": "circle", "anchor": "center", "position": [-9, -33], "size": [11, 13], "style": {"fill": "#e8a878"}},
        {"id": "p_cheek", "type": "ellipse", "anchor": "center", "position": [13, -24], "size": [12, 8], "style": {"fill": "rgba(255,120,90,0.28)"}},
        {"id": "p_nose", "type": "ellipse", "anchor": "center", "position": [21, -32], "size": [18, 9], "rotation": 22, "style": {"fill": "#eda06e"}},
    ] + eye("p_eye1", 11, -41, 7) + eye("p_eye2", 24, -40, 6.5) + [
        {"id": "p_glass1", "type": "circle", "anchor": "center", "position": [11, -41], "size": [19, 19], "style": {"stroke": "#8a4a38", "stroke_width": 2.5}},
        {"id": "p_glass2", "type": "circle", "anchor": "center", "position": [24, -40], "size": [17, 17], "style": {"stroke": "#8a4a38", "stroke_width": 2.5}},
        {"id": "p_bridge", "type": "line", "vertices": [[16, -43], [20, -43]], "size": [4, 0], "style": {"stroke": "#8a4a38", "stroke_width": 2.5}},
        {"id": "p_temple", "type": "line", "vertices": [[3, -44], [-10, -42]], "size": [13, 2], "style": {"stroke": "#8a4a38", "stroke_width": 2.5}},
        {"id": "p_brow1", "type": "rounded-rect", "position": [3, -54], "size": [13, 4], "corner_radius": 2, "rotation": -10, "style": {"fill": "#26303f"}},
        {"id": "p_brow2", "type": "rounded-rect", "position": [17, -53], "size": [12, 4], "corner_radius": 2, "rotation": -6, "style": {"fill": "#26303f"}},
        {"id": "p_smile", "type": "path", "path": "M9 -20 Q17 -14 26 -19", "style": {"stroke": "#8a5a44", "stroke_width": 2.5}},
        {"id": "p_shine", "type": "ellipse", "anchor": "center", "position": [-5, -56], "size": [17, 9], "rotation": -20, "style": {"fill": "rgba(255,255,255,0.45)"}},
    ]
    head = {"id": "p_head_g", "type": "group", "position": [2, -98],
            "animations": [anim("rotation", f"-3 - 2.4*sin(time*{W} + {phase} + 0.5)")],
            "children": head_children}
    torso_children = [
        leg("p_leg_far", 3, "3.54159", cfg),
        {"id": "p_kurta", "type": "rounded-rect", "position": [-14, -106], "size": [28, 118], "corner_radius": 12,
         "style": {"gradient": {"type": "linear", "from": [0, 0], "to": [28, 118], "stops": [
             {"offset": 0.0, "color": "#e6e35c"}, {"offset": 1.0, "color": "#b7c23e"}]}}},
        {"id": "p_slit", "type": "line", "vertices": [[9, -16], [11, 8]], "size": [2, 24], "style": {"stroke": "#93a032", "stroke_width": 2.5}},
        head,
    ]
    torso = {"id": "p_torso", "type": "group", "position": [0, 0],
             "animations": [anim("rotation", lean)], "children": torso_children}
    return {"id": "patlu", "type": "group", "position": [548, 324], "scale": 0.94,
            "animations": [anim("y", f"324 - 4*abs(sin(time*{W} + 0.75))"),
                           anim("rotation", f"1.6*sin(time*{W} + {phase})")],
            "children": [arm("p_arm_far", -6, -92, "0.4", cfg), torso,
                         leg("p_leg_near", -2, "0.4", cfg),
                         arm("p_arm_near", 6, -94, "3.54159", cfg)]}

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

trees = []
for i in range(3):
    trees.append({"id": f"tree{i}", "type": "group", "position": [0, 0],
                  "animations": [anim("x", f"980 - mod(time*180 + {420 + i * 480}, 1440)")],
                  "children": [
                      {"id": f"tree{i}t", "type": "rect", "position": [-4, 392], "size": [9, 42], "style": {"fill": "#6b4a2f"}},
                      {"id": f"tree{i}c1", "type": "circle", "anchor": "center", "position": [0, 372], "size": [52, 52], "style": {"fill": "#4d8a56"}},
                      {"id": f"tree{i}c2", "type": "circle", "anchor": "center", "position": [-18, 388], "size": [36, 36], "style": {"fill": "#5d9c66"}},
                      {"id": f"tree{i}c3", "type": "circle", "anchor": "center", "position": [19, 390], "size": [34, 34], "style": {"fill": "#3f7d4b"}}]})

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
    "schema": "motionblood/v1", "validation": "strict",
    "project": {"name": "Motu Patlu Walking - MotionBlood",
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
        {"id": "bg_far", "objects": buildings + trees},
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
print("written examples/motu-patlu/video.yaml (v2 reference-matched)")
