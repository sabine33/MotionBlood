export const tutorials = [
  {
    slug: "install-the-skill",
    title: "Install the Motionblood skill for AI agents",
    excerpt: "Give OpenCode, Claude Code, Codex, Cursor or Gemini CLI the full MotionBlood language, workflow and diagnostics in one command.",
    level: "Beginner",
    minutes: 3,
    tag: "AI Agents",
    steps: [
      {
        title: "Install the skill",
        body: "Pick the method that matches your harness. The skill is a self-contained SKILL.md plus references, synced automatically from the MotionBlood repository.",
        code: "npx skills add sabine33/motionblood-video\n\n# or clone directly\ngit clone https://github.com/sabine33/motionblood-video.git \\\n  ~/.agents/skills/motionblood-video",
      },
      {
        title: "Install the motionblood CLI",
        body: "The skill teaches the agent the language; rendering needs the motionblood binary built with Blood 0.0.25+ and ffmpeg for MP4 encoding.",
        code: "curl -fsSLO https://github.com/anomalyco/blood/raw/HEAD/tools/install/install.sh\nsh install.sh --version 0.0.25\n\ngit clone https://github.com/sabine33/MotionBlood.git\ncd MotionBlood\nblood pkg fetch && blood build -o motionblood\n./motionblood doctor",
      },
      {
        title: "Ask your agent for a video",
        body: "Prompt in plain English. The agent plans the scenes, writes one complete video.yaml, validates it with check + lint, reviews a snapshot and renders the final MP4.",
        code: "\"Create a 15-second red product launch video from video.yaml\n with kinetic type, a 3D orb and a final CTA. Render MP4.\"",
      },
    ],
  },
  {
    slug: "first-yaml-video",
    title: "Your first YAML video in 60 seconds",
    excerpt: "Write a minimal schema motionblood/v1 project, validate it, snapshot a still and render a deterministic MP4.",
    level: "Beginner",
    minutes: 5,
    tag: "Getting started",
    steps: [
      {
        title: "Create video.yaml",
        body: "Every project has a schema, project settings, at least one composition and layers containing objects. Positions use a top-left origin with +y down.",
        code: "schema: motionblood/v1\nproject:\n  name: \"Hello Motionblood\"\n  settings:\n    width: 1280\n    height: 720\n    fps: 30\n    duration: 4s\n    background: \"#080104\"\n    color:\n      palette: {ink: \"#f8fafc\", red: \"#ff2442\"}\ncompositions:\n  - id: main\n    layers:\n      - id: stage\n        objects:\n          - id: orb\n            type: circle\n            anchor: center\n            position: [640, 360]\n            size: [160, 160]\n            style:\n              gradient:\n                type: radial\n                stops:\n                  - {offset: 0.0, color: \"#ff5c73\"}\n                  - {offset: 1.0, color: \"#ff2442\"}\n            animations:\n              - {preset: pop-in, start: 0s, duration: 0.6s}\n              - {property: y, from: 360, to: 310, start: 0s, duration: 4s, easing: ease-in-out, yoyo: true, repeat: infinite}",
      },
      {
        title: "Validate and review",
        body: "check and lint run in milliseconds. Snapshot writes review frames you can inspect before spending time on a full render.",
        code: "motionblood check  video.yaml\nmotionblood lint   video.yaml --strict\nmotionblood snapshot video.yaml --at \"0.5s,2s,3.5s\"",
      },
      {
        title: "Render",
        body: "PPM frames are the fast path when ffmpeg will encode the MP4 anyway. Use --mp4 to write final.mp4 into the output directory.",
        code: "motionblood render video.yaml --output out --format ppm --mp4\nls out/final.mp4",
      },
    ],
  },
  {
    slug: "kinetic-typography",
    title: "Kinetic typography, reveals and VFX",
    excerpt: "Use components, expression scripts, text_reveal and composition effects to build polished motion-graphics sequences.",
    level: "Intermediate",
    minutes: 8,
    tag: "Motion graphics",
    steps: [
      {
        title: "Animate with tweens, presets and expressions",
        body: "Animations are declarative entries. Presets cover fade/slide/pop/pulse/spin/bounce/shake; expressions handle procedural motion with deterministic builtins.",
        code: "animations:\n  - {preset: slide-in-up, start: 0.2s, duration: 0.7s, amount: 40, easing: ease-out}\n  - property: rotation\n    start: 0s\n    duration: 4s\n    repeat: infinite\n    keyframes:\n      - {time: 0s, value: 0, easing: ease-out}\n      - {time: 2s, value: 180}\n  - property: x\n    start: 0s\n    duration: 999s\n    expression: \"640 + 120*sin(time*1.4)\"",
      },
      {
        title: "Add a VFX stack",
        body: "Composition effects apply to the finished frame in order. Every required parameter must be present. Glow, vignette, grain, chromatic aberration and blur are supported.",
        code: "effects:\n  - {type: glow, radius: 8, color: [255, 36, 66, 160], intensity: 0.35}\n  - {type: chromatic_aberration, amount: 2.0, angle_degrees: 0}\n  - {type: vignette, amount: 0.36, radius: 0.5, softness: 0.5}\n  - {type: grain, amount: 0.025, seed: 31}",
      },
      {
        title: "Make reusable components",
        body: "Components expand into groups of compiled children. Props substitute {{placeholders}} in every string scalar, including animations.",
        code: "components:\n  badge:\n    params:\n      label: {default: \"NEW\", required: false}\n    objects:\n      - {id: bg, type: rounded-rect, size: [120, 36], corner_radius: 18, style: {fill: \"$red\"}}\n      - {id: txt, type: text, text: \"{{label}}\", anchor: center, position: [60, 18]}\ncompositions:\n  - id: main\n    layers:\n      - id: l\n        objects:\n          - {id: b, type: instance, component: badge, position: [64, 64], props: {label: \"LIVE\"}}",
      },
    ],
  },
  {
    slug: "timelines-and-camera",
    title: "Timelines, cuts and camera moves",
    excerpt: "Cut multiple compositions together, trim work areas, loop clips and animate a 2D camera with pan, zoom and roll.",
    level: "Intermediate",
    minutes: 6,
    tag: "Editing",
    steps: [
      {
        title: "Create a multi-scene timeline",
        body: "Each clip references a composition by id. work_area limits which part of the timeline is rendered; default_timeline selects it automatically.",
        code: "default_timeline: film\ntimelines:\n  - id: film\n    duration: 12s\n    work_area: {start: 0s, end: 12s}\n    tracks:\n      - id: picture\n        clips:\n          - {id: s1, composition: intro, start: 0s, duration: 3s}\n          - {id: s2, composition: body,  start: 3s, duration: 6s}\n          - {id: s3, composition: outro, start: 9s, duration: 3s}",
      },
      {
        title: "Animate the camera",
        body: "Camera properties live inside camera.animate. Target is the canvas point held fixed; position pans; rotation rolls; zoom pushes in.",
        code: "compositions:\n  - id: main\n    camera:\n      zoom: 1.0\n      target: [640, 360]\n      animate:\n        - {property: camera.zoom, from: 1.0, to: 1.25, start: 0s, duration: 6s, easing: ease-in-out}\n        - {property: camera.position.x, from: 0, to: 80, start: 0s, duration: 6s}\n        - {property: camera.rotation.z, from: -2, to: 2, start: 0s, duration: 6s, yoyo: true, repeat: infinite}",
      },
      {
        title: "Render the film",
        body: "Render only the work area at timeline fps. Output frames start at 000000 and final.mp4 is encoded with libx264/yuv420p.",
        code: "motionblood render video.yaml --timeline film \\\n  --output out --format ppm --mp4",
      },
    ],
  },
  {
    slug: "native-3d",
    title: "Build a native 3D scene",
    excerpt: "Enable the perspective 3D pass with procedural mesh primitives, materials, lights, starfield sky, bloom and filmic tonemapping.",
    level: "Advanced",
    minutes: 10,
    tag: "3D",
    steps: [
      {
        title: "Switch the camera to perspective",
        body: "Set projection: perspective on a composition camera. The 3D pass renders behind 2D layers; animate camera.position, target and fov in camera.animate.",
        code: "camera:\n  projection: perspective\n  fov: 42\n  position: [0, 34, 120]\n  target: [0, 0, 0]\n  sky: space\n  sky_density: 1.1\n  sky_seed: 7\n  sky_nebula: 0.25\n  bloom: 0.85\n  bloom_threshold: 0.7\n  exposure: 1.05",
      },
      {
        title: "Add lights and meshes",
        body: "Meshes use procedural primitives and material patterns: sun, earth, mars, bands, rings, rock, noise, backdrop and floor. Point, directional and ambient lights shade the scene.",
        code: "layers:\n  - id: space\n    objects:\n      - {id: key, type: light, position: [0, 0, 0],\n         light: {kind: point, color: \"#fff0d2\", intensity: 2.6}}\n      - id: sun\n        type: mesh\n        mesh:\n          primitive: sphere\n          radius: 13\n          material: {pattern: sun, color: \"#ffb703\", color2: \"#fb8500\", emissive_strength: 1.8}\n      - id: planet\n        type: mesh\n        position: [38, 2, 0]\n        mesh:\n          primitive: sphere\n          radius: 6.5\n          material: {pattern: earth, color: \"#1d4ed8\", color2: \"#16a34a\", color3: \"#f8fafc\"}",
      },
      {
        title: "Orbit with animated groups",
        body: "Wrap a mesh in a group and animate rotation.y or position.z to orbit. 3D transforms accept position/rotation/scale components x, y and z.",
        code: "animations:\n  - {property: rotation.y, from: 0, to: 360, start: 0s, duration: 6s, easing: linear, repeat: infinite}\n\n# render a still or MP4\nmotionblood frame video.yaml --composition orbit --time 2s --output frame.png\nmotionblood render video.yaml --composition orbit --output out --mp4",
      },
    ],
  },
  {
    slug: "debug-and-ship",
    title: "Debug diagnostics, lint and blank frames",
    excerpt: "Read E###/MB### codes, fix lint findings in one pass, measure frames when you cannot view them and ship clean renders.",
    level: "Beginner",
    minutes: 4,
    tag: "Quality",
    steps: [
      {
        title: "Know the key diagnostics",
        body: "E001 unknown key (strict), E002 schema must be motionblood/v1, E030 unknown component, E032 missing required prop, E090 effect missing param, E110 unknown variable, E111 bad camera zoom. MB301 marks unsupported CLI verbs/flags.",
        code: "motionblood check video.yaml\nmotionblood check video.yaml --permissive\nmotionblood docs lint",
      },
      {
        title: "Fix lint findings",
        body: "lint reports missing assets/clip compositions as errors and sweep_static, empty_scene, object_offscreen, text_overflow, clip_overlap, zero_length_clip and zero_duration_timeline as warnings. --strict fails on warnings too.",
        code: "motionblood lint video.yaml --json\nmotionblood lint video.yaml --strict",
      },
      {
        title: "Measure a frame when you cannot view it",
        body: "Check that a frame is not blank and see its bounding box and centre colour with Pillow + NumPy.",
        code: "python3 - <<'PY'\nfrom PIL import Image\nimport numpy as np\nim = np.asarray(Image.open('frame.png').convert('RGB')).astype(int)\nmask = im.sum(2) > 60\nys, xs = np.where(mask)\nprint('blank' if mask.sum()==0 else (xs.min(), xs.max(), ys.min(), ys.max(), mask.sum()))\nPY",
      },
    ],
  },
];

export const getTutorial = (slug) => tutorials.find(t => t.slug === slug);
