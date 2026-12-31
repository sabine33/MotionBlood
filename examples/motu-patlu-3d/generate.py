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

def material(color, rough=0.6, spec=0.2, extra=None):
    d = {"pattern": "solid", "color": color, "roughness": rough, "specular": spec}
    if extra: d.update(extra)
    return d

def ball(mid, radius, mat, pos, scale=None, segs=24, rings=12, anims=None, rot=None, children=None):
    m = {"primitive": "sphere", "radius": radius, "segments": segs, "rings": rings, "material": mat}
    o = {"id": mid, "type": "mesh", "position": pos, "mesh": m}
    if scale: o["scale"] = scale
    if rot: o["rotation"] = rot
    if anims: o["animations"] = anims
    if children: o["children"] = children
    return o

def cyl(mid, radius, height, mat, pos, segs=16, rot=None, anims=None):
    m = {"primitive": "cylinder", "radius": radius, "size": [1, height, 1], "segments": segs, "material": mat}
    o = {"id": mid, "type": "mesh", "position": pos, "mesh": m}
    if rot: o["rotation"] = rot
    if anims: o["animations"] = anims
    return o

def torus(mid, major, tube, mat, pos, rot=None, segs=26, rings=10):
    m = {"primitive": "torus", "inner_radius": major - tube, "outer_radius": major + tube,
         "segments": segs, "rings": rings, "material": mat}
    o = {"id": mid, "type": "mesh", "position": pos, "mesh": m}
    if rot: o["rotation"] = rot
    return o

def grp(gid, pos, anims=None, rot=None, children=None):
    o = {"id": gid, "type": "group", "position": pos}
    if rot: o["rotation"] = rot
    if anims: o["animations"] = anims
    if children: o["children"] = children
    return o

# ---------------------------------------------------------------- Motu (3D)
def make_motu(x, z):
    skin = material("#f0b184", 0.55, 0.18, {"atmosphere": "#ff8f66", "atmosphere_strength": 0.22})
    red = material("#d92c2c", 0.82, 0.06)
    red2 = material("#c2262a", 0.82, 0.06)
    navy = material("#232c4f", 0.78, 0.10)
    paj = material("#e8c24e", 0.75, 0.08)
    shoe = material("#1a1a20", 0.35, 0.45)
    eye_w = material("#f6f7fb", 0.12, 0.5)
    iris = material("#2f6fd0", 0.2, 0.45)
    pupil = material("#0d1016", 0.15, 0.5)
    dark = material("#1e242e", 0.5, 0.25)

    hip_y = 68.0
    L1, L2 = 30.0, 30.0
    amp, kb, ka = 26.0, 10.0, 22.0

    def leg(gid, zoff, phase, centred):
        t_e = f"{amp}*sin(time*{W} + {phase})"
        k_e = f"({kb} + {ka}*pow(max(0, sin(time*{W} + {phase} - 1.15)), 1.5))"
        foot_e = f"-({t_e} + {k_e}) + 9*sin(time*{W} + {phase} - 2.1)"
        return grp(gid, [0, 0, zoff], [anim("rotation.z", t_e)], None, [
            cyl(gid + "_thigh", 9.6, L1, paj, [0, -L1 / 2, 0], 18),
            grp(gid + "_knee", [0, -L1, 0], [anim("rotation.z", "-" + k_e)], None, [
                ball(gid + "_kj", 9.6, paj, [0, 0, 0], None, 20, 10),
                cyl(gid + "_shin", 8.6, L2, paj, [0, -L2 / 2, 0], 18),
                grp(gid + "_ankle", [0, -L2, 0], [anim("rotation.z", foot_e)], None, [
                    ball(gid + "_shoe", 8.5, shoe, [7, -3, 0], [1.65, 0.6, 0.95], 18, 9),
                ]),
            ]),
        ])

    def arm(gid, pos, phase, amp_arm=18.0, elbow=16.0, ea=8.0):
        t_e = f"-{amp_arm}*sin(time*{W} + {phase})"
        el_e = f"{elbow} + {ea}*sin(time*{W} + {phase} + 0.7)"
        return grp(gid, pos, [anim("rotation.z", t_e)], None, [
            cyl(gid + "_upper", 8.8, 30, red2, [0, -15, 0], 16),
            grp(gid + "_elbow", [0, -30, 0], [anim("rotation.z", el_e)], None, [
                ball(gid + "_ej", 8.8, red2, [0, 0, 0], None, 18, 9),
                cyl(gid + "_fore", 7.8, 28, red2, [0, -14, 0], 16),
                ball(gid + "_hand", 8.8, skin, [0, -30, 0], [1.1, 0.88, 0.95], 18, 9),
            ]),
        ])

    # face features (relative to head centre)
    face = [
        ball("m_ear_n", 4.5, skin, [-3, -2, 25.0], [0.55, 1.25, 0.85], 14, 8),
        ball("m_ear_f", 4.5, skin, [-3, -2, -25.0], [0.55, 1.25, 0.85], 14, 8),
        ball("m_nose", 5.6, skin, [26.5, 0, 4], [1.25, 0.95, 1.05], 18, 9),
        ball("m_tuft1", 5.2, dark, [-23.5, -6, 0], [0.8, 1.1, 1.2], 14, 8),
        ball("m_tuft2", 3.6, dark, [-26, -16, 2], None, 12, 6),
        ball("m_tuft3", 3.0, dark, [-25, -12, -3], None, 12, 6),
    ]
    for i, zz in enumerate([8.6, -8.6]):
        face += [
            ball(f"m_eyew{i}", 5.4, eye_w, [22.3, 6, zz], [0.8, 1, 1], 16, 9),
            ball(f"m_iris{i}", 2.9, iris, [26.0, 6, zz], None, 14, 8),
            ball(f"m_pupil{i}", 1.6, pupil, [27.9, 6, zz], None, 12, 6),
            ball(f"m_brow{i}", 5.0, dark, [23.2, 13.6, zz], [0.55, 0.32, 1.35], 14, 8),
            ball(f"m_mo{i}", 6.6, dark, [24.5, -9.5, zz * 0.75], [0.62, 0.44, 1.5], 14, 8),
            ball(f"m_moc{i}", 2.9, dark, [22.5, -6.8, zz * 1.95], None, 12, 6),
        ]
    head = grp("m_head_g", [4, 96, 0], [anim("rotation.z", f"4 + 1.5*sin(time*{W} + 0.5)")], None,
               [ball("m_head", 26, skin, [0, 0, 0], [1.06, 1.0, 0.94], 36, 18)] + face)

    torso = grp("m_torso", [0, 0, 0], [anim("rotation.z", f"-(5 + 2*sin(time*{W}))")], None, [
        ball("m_belly", 42, red, [3, 42, 0], [1.0, 1.06, 0.93], 36, 18),
        ball("m_vest", 42.5, navy, [-1, 62, 0], [0.99, 0.60, 0.94], 36, 18),
        ball("m_vest_btn", 1.8, material("#f8fafc", 0.3, 0.4), [36.5, 52, 13], None, 10, 6),
        head,
    ])

    return grp("motu", [x, hip_y, z],
               [anim("position.y", f"{hip_y} + 4.5*abs(sin(time*{W} + 0.3))"),
                anim("rotation.z", f"1.6*sin(time*{W})")], None, [
        leg("m_leg_near", 14, "0", True),
        leg("m_leg_far", -14, "3.14159", False),
        torso,
        arm("m_arm_near", [0, 78, 36], "3.14159"),
        arm("m_arm_far", [0, 78, -36], "0"),
    ])

# ---------------------------------------------------------------- Patlu (3D)
def make_patlu(x, z):
    skin = material("#f2b98a", 0.55, 0.18, {"atmosphere": "#ff9a70", "atmosphere_strength": 0.2})
    yellow = material("#dfd848", 0.78, 0.08)
    yellow2 = material("#c8c23c", 0.78, 0.08)
    orange = material("#e89b5a", 0.62, 0.14)
    shoe = material("#1a1a20", 0.35, 0.45)
    eye_w = material("#f6f7fb", 0.12, 0.5)
    iris = material("#3b6fd8", 0.2, 0.45)
    pupil = material("#0d1016", 0.15, 0.5)
    dark = material("#1e242e", 0.5, 0.25)
    brown = material("#8a4a38", 0.35, 0.35)

    hip_y = 84.0
    L1, L2 = 40.0, 40.0
    amp, kb, ka = 19.0, 12.0, 24.0

    def leg(gid, zoff, phase):
        t_e = f"{amp}*sin(time*{W} + {phase})"
        k_e = f"({kb} + {ka}*pow(max(0, sin(time*{W} + {phase} - 1.15)), 1.5))"
        foot_e = f"-({t_e} + {k_e}) + 9*sin(time*{W} + {phase} - 2.1)"
        return grp(gid, [0, 0, zoff], [anim("rotation.z", t_e)], None, [
            cyl(gid + "_thigh", 6.0, L1, orange, [0, -L1 / 2, 0], 16),
            grp(gid + "_knee", [0, -L1, 0], [anim("rotation.z", "-" + k_e)], None, [
                ball(gid + "_kj", 6.0, orange, [0, 0, 0], None, 18, 9),
                cyl(gid + "_shin", 5.4, L2, orange, [0, -L2 / 2, 0], 16),
                grp(gid + "_ankle", [0, -L2, 0], [anim("rotation.z", foot_e)], None, [
                    ball(gid + "_shoe", 8.0, shoe, [7, -3, 0], [1.7, 0.6, 0.9], 16, 8),
                ]),
            ]),
        ])

    def arm(gid, pos, phase, amp_arm=24.0, elbow=18.0, ea=9.0):
        t_e = f"-{amp_arm}*sin(time*{W} + {phase})"
        el_e = f"{elbow} + {ea}*sin(time*{W} + {phase} + 0.6)"
        return grp(gid, pos, [anim("rotation.z", t_e)], None, [
            cyl(gid + "_upper", 5.8, 34, yellow2, [0, -17, 0], 14),
            grp(gid + "_elbow", [0, -34, 0], [anim("rotation.z", el_e)], None, [
                ball(gid + "_ej", 5.8, yellow2, [0, 0, 0], None, 16, 8),
                cyl(gid + "_fore", 5.0, 32, yellow2, [0, -16, 0], 14),
                ball(gid + "_hand", 6.4, skin, [0, -34, 0], [1.1, 0.88, 0.95], 16, 8),
            ]),
        ])

    face = [
        ball("p_ear_n", 4.6, skin, [-3, 2, 16.0], [0.55, 1.2, 0.8], 14, 8),
        ball("p_ear_f", 4.6, skin, [-3, 2, -16.0], [0.55, 1.2, 0.8], 14, 8),
        ball("p_nose", 4.6, skin, [18.6, 1, 4.5], [1.9, 0.72, 0.85], 18, 9),
        ball("p_smile", 2.0, dark, [15.0, -12.5, 4.6], [2.0, 0.30, 0.40], 12, 6),
        ball("p_hair_n", 2.9, dark, [-12, 2, 15.8], [0.7, 1.2, 0.5], 12, 7),
        ball("p_hair_f", 2.9, dark, [-12, 2, -15.8], [0.7, 1.2, 0.5], 12, 7),
        torus("p_glass_n", 6.2, 0.95, brown, [15.6, 7, 6.4], [0, 0, -90], 26, 9),
        torus("p_glass_f", 6.2, 0.95, brown, [15.6, 7, -6.4], [0, 0, -90], 26, 9),
        cyl("p_bridge", 0.85, 2.2, brown, [15.7, 8.6, 0], 8, [90, 0, 0]),
        cyl("p_temple_n", 0.75, 8.0, brown, [5.5, 9.0, 14.4], 8, [90, 0, 0]),
        cyl("p_temple_f", 0.75, 8.0, brown, [5.5, 9.0, -14.4], 8, [90, 0, 0]),
    ]
    for i, zz in enumerate([6.4, -6.4]):
        face += [
            ball(f"p_eyew{i}", 4.4, eye_w, [13.6, 7, zz], [0.75, 1, 1], 16, 9),
            ball(f"p_iris{i}", 2.4, iris, [17.0, 7, zz], None, 14, 8),
            ball(f"p_pupil{i}", 1.3, pupil, [18.8, 7, zz], None, 12, 6),
            ball(f"p_brow{i}", 4.2, dark, [14.6, 15.6, zz], [0.5, 0.3, 1.3], 14, 8),
        ]
    head = grp("p_head_g", [2, 102, 0], [anim("rotation.z", f"2 + 1.5*sin(time*{W} + 0.9)")], None,
               [ball("p_head", 24, skin, [0, 0, 0], [0.72, 1.05, 0.68], 36, 18)] + face)

    torso = grp("p_torso", [0, 0, 0], [anim("rotation.z", f"-(3 + 1.8*sin(time*{W} + 0.4))")], None, [
        cyl("p_neck", 4.6, 16, skin, [0, 76, 0], 14),
        ball("p_kurta", 30, yellow, [0, 32, 0], [0.62, 1.30, 0.54], 36, 18),
        head,
    ])

    return grp("patlu", [x, hip_y, z],
               [anim("position.y", f"{hip_y} + 4.5*abs(sin(time*{W} + 0.55))"),
                anim("rotation.z", f"1.2*sin(time*{W} + 0.4)")], None, [
        leg("p_leg_near", 9, "0.4"),
        leg("p_leg_far", -9, "3.54159"),
        torso,
        arm("p_arm_near", [0, 62, 17], "3.54159"),
        arm("p_arm_far", [0, 62, -17], "0.4"),
    ])

# ---------------------------------------------------------------- scene
ground_mat = {"pattern": "floor", "color": "#6b7482", "color2": "#5f6876", "color3": "#4a4f58",
              "spot_color": "#d8cfae", "scale": 1.0, "roughness": 0.9, "specular": 0.05}
ground = {"id": "ground", "type": "mesh", "position": [0, 0, 0],
          "mesh": {"primitive": "plane", "size": [2400, 1, 800], "material": ground_mat},
          "animations": [anim("position.x", "-mod(time*104, 50)")]}

backdrop_mat = {"pattern": "backdrop", "color": "#1d2c45", "color2": "#6b86a8", "roughness": 1.0, "specular": 0.0}
backdrop = {"id": "backdrop", "type": "mesh", "position": [0, 350, -420], "rotation": [90, 0, 0],
            "mesh": {"primitive": "plane", "size": [3000, 1, 700], "material": backdrop_mat}}

shadow_mat = {"pattern": "solid", "color": "#05070b", "opacity": 0.42, "roughness": 1.0, "specular": 0.0}
shadow_m = {"id": "shadow_motu", "type": "mesh", "position": [-50, 0.6, 8], "scale": [1.35, 1, 1],
            "mesh": {"primitive": "disc", "radius": 44, "segments": 36, "material": shadow_mat},
            "animations": [anim("scale.x", f"1.35 - 0.22*abs(sin(time*{W} + 0.3))")]}
shadow_p = {"id": "shadow_patlu", "type": "mesh", "position": [48, 0.6, -20], "scale": [1.05, 1, 1],
            "mesh": {"primitive": "disc", "radius": 30, "segments": 32, "material": shadow_mat},
            "animations": [anim("scale.x", f"1.05 - 0.16*abs(sin(time*{W} + 0.55))")]}

lights = [
    {"id": "light_amb", "type": "light", "light": {"kind": "ambient", "color": "#7f8fb8", "intensity": 0.46}},
    {"id": "light_key", "type": "light", "position": [230, 380, 420],
     "light": {"kind": "point", "color": "#fff2e0", "intensity": 2.5, "range": 0}},
    {"id": "light_fill", "type": "light", "position": [-280, 180, 330],
     "light": {"kind": "point", "color": "#9ec3ff", "intensity": 0.8, "range": 0}},
    {"id": "light_rim", "type": "light",
     "light": {"kind": "directional", "color": "#cfe0ff", "intensity": 1.05, "direction": [0.45, -0.45, 1.0]}},
]

doc = {
    "schema": "motionblood/v1", "validation": "strict",
    "project": {"name": "Motu Patlu 3D Walk - MotionBlood",
                "settings": {"width": 1280, "height": 720, "fps": 30, "duration": "8s", "background": "#141b26",
                             "color": {"palette": {"ink": "#f3ede1", "dim": "#9fc0ff"}}}},
    "compositions": [{"id": "main", "duration": "8s", "background": "#141b26",
        "camera": {"projection": "perspective", "fov": 31, "position": [206, 114, 430], "target": [6, 100, 0],
                   "near": 10, "far": 4000, "sky": "none", "bloom": 0.18, "bloom_threshold": 0.88,
                   "bloom_radius": 14, "exposure": 1.06,
                   "animate": [
                       anim("camera.position.x", "206 + 22*sin(0.35*time)"),
                       anim("camera.position.y", "114 + 6*sin(0.5*time + 0.7)"),
                       anim("camera.target.x", "6 + 1.5*sin(0.35*time + 0.3)")]},
        "layers": [
            {"id": "world", "objects": [backdrop, ground] + lights + [shadow_m, shadow_p]},
            {"id": "duo", "objects": [make_patlu(50, -20), make_motu(-48, 8)]},
            {"id": "overlay", "objects": [
                {"id": "title", "type": "text", "text": "MOTU PATLU", "position": [40, 28],
                 "text_reveal": {"mode": "characters", "start": "0.2s", "duration": "1.2s"},
                 "style": {"font_size": 40, "color": "$ink", "letter_spacing": 4}},
                {"id": "sub", "type": "text", "text": "REALISTIC 3D WALK · MOTIONBLOOD BLOOD ENGINE",
                 "position": [42, 84], "style": {"font_size": 13, "color": "$dim", "letter_spacing": 2},
                 "animations": [{"preset": "fade-in", "start": "0.8s", "duration": "1s"}]},
            ]},
        ]}],
}

open("examples/motu-patlu-3d/video.yaml", "w").write("\n".join(emit(doc)) + "\n")
print("written examples/motu-patlu-3d/video.yaml")
