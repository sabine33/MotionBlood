export const site = {
  name: "Motionblood",
  brand: "MotionBlood",
  title: "Motionblood — Declarative YAML Video-as-Code Engine Built on Blood",
  tagline: "Turn version-controlled YAML specs into deterministic MP4s at native Blood speed.",
  subline: "Also a fast video rendering engine made with Blood — deterministic, GPU-free, and built for AI agents.",
  description:
    "Motionblood is a declarative YAML video-as-code engine built on Blood and a fast video rendering engine made with Blood. Turn version-controlled YAML specs into deterministic MP4s, 2D motion graphics and native 3D. Install the motionblood-video skill for AI agents.",
  url: process.env.NEXT_PUBLIC_SITE_URL || "https://motionblood.vercel.app",
  github: "https://github.com/sabine33/MotionBlood",
  skillRepo: "https://github.com/sabine33/motionblood-video",
  release: "https://github.com/sabine33/MotionBlood/releases/tag/v1.0.0",
  version: "1.0.0",
  keywords: [
    "motionblood", "blood-lang", "video-as-code", "yaml", "video-rendering",
    "cli", "motion-graphics", "ai-agents", "deterministic-video",
    "declarative video", "code video generator", "mp4 renderer", "native 3d renderer",
    "motionscript", "ai agent skill", "open source video engine", "no gpu video renderer",
  ],
};

export const installMethods = [
  {
    id: "npx",
    label: "npx skills",
    command: "npx skills add sabine33/motionblood-video",
    note: "Works with OpenCode, Claude Code, Codex, Cursor, Gemini CLI and any Agent Skills harness.",
  },
  {
    id: "git",
    label: "git clone",
    command: "git clone https://github.com/sabine33/motionblood-video.git ~/.agents/skills/motionblood-video",
    note: "Clone directly into your agent's skills directory.",
  },
  {
    id: "curl",
    label: "install.sh",
    command: "curl -fsSL https://raw.githubusercontent.com/sabine33/motionblood-video/main/install.sh | sh",
    note: "Installs into ~/.agents/skills/motionblood-video and ~/.claude/skills/motionblood-video.",
  },
];

export const features = [
  {
    title: "Declarative YAML",
    body: "One reviewable video.yaml describes shapes, text, images, VFX, timelines, camera moves and 3D meshes. Version-controlled like code.",
    icon: "◈",
  },
  {
    title: "Deterministic MP4s",
    body: "Identical input produces identical frames at every timestamp. PNG, JPG, PPM or libx264 MP4 — no GPU, no browser, no Node runtime.",
    icon: "▶",
  },
  {
    title: "Native CPU 3D",
    body: "Perspective camera, procedural primitives and materials (sun, earth, mars, bands, rings, rock, floor), lights, starfield sky and bloom.",
    icon: "⬢",
  },
  {
    title: "Red-hot performance",
    body: "A fast video rendering engine made with Blood: scanline span rasterization, prefix-sum blur, LUT vignette and cached image decode.",
    icon: "⚡",
  },
  {
    title: "AI-agent ready",
    body: "The installable motionblood-video skill teaches any coding agent the full schema, workflow, recipes and diagnostics.",
    icon: "✦",
  },
  {
    title: "Strict diagnostics",
    body: "Strict/permissive schema validation, E001–E111 and MB114/MB201/MB301 diagnostics, lint, snapshots, doctor and built-in docs.",
    icon: "✓",
  },
];

export const steps = [
  {
    n: "01",
    title: "Write YAML",
    body: "Describe your scene, timeline, effects and 3D objects in one MotionScript file — schema motionblood/v1.",
    code: "schema: motionblood/v1\nproject:\n  name: Launch Film\ncompositions:\n  - id: main\n    layers:\n      - id: hero\n        objects: [...]",
  },
  {
    n: "02",
    title: "Validate in milliseconds",
    body: "Run motionblood check and lint. Fix every diagnostic in one pass before rendering a single frame.",
    code: "motionblood check video.yaml\nmotionblood lint  video.yaml --strict",
  },
  {
    n: "03",
    title: "Render deterministic MP4",
    body: "Evaluate any timestamp, snapshot stills, then render frames and encode MP4 at native Blood speed.",
    code: "motionblood render video.yaml \\\n  --output out --format ppm --mp4",
  },
];

export const faqs = [
  {
    q: "What is Motionblood?",
    a: "Motionblood is a declarative YAML video-as-code engine built on Blood. It compiles one video.yaml file (schema motionblood/v1) into deterministic PNG frames, MP4s and a native CPU 3D pass — no GPU, browser or Node runtime.",
  },
  {
    q: "Is Motionblood a fast video rendering engine?",
    a: "Yes. Motionblood is a fast video rendering engine made with Blood: scanline span rasterization, prebaked camera matrices, prefix-sum blur, LUT vignette and cached image decode deliver around 10–22ms/frame at 640×360 on a 2-core VM.",
  },
  {
    q: "How do I install the Motionblood skill for AI agents?",
    a: "Run npx skills add sabine33/motionblood-video, or clone https://github.com/sabine33/motionblood-video into ~/.agents/skills/motionblood-video. The skill is auto-synced from the MotionBlood repository every 15 minutes.",
  },
  {
    q: "Does Motionblood support 3D?",
    a: "Yes — native CPU 3D with a perspective camera, procedural mesh primitives (sphere, box, plane, ring, disc, cylinder, cone, torus, inline), procedural materials, point/directional/ambient lights, starfield sky and threshold bloom.",
  },
  {
    q: "Which AI coding agents does the skill work with?",
    a: "Any harness that loads Agent Skills: OpenCode, Claude Code, Codex, Cursor, Gemini CLI and more. It ships as SKILL.md + references and as a Claude plugin manifest.",
  },
  {
    q: "Is Motionblood open source?",
    a: "Yes. The engine, schema, examples and skill are MIT licensed. Source, 30-second intro film and showcase films are on GitHub at sabine33/MotionBlood.",
  },
];
