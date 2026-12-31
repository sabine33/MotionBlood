import CodeBlock from "@/components/CodeBlock";
import Link from "next/link";

export const metadata = {
  title: "Docs — Motionblood schema, CLI and engine",
  description: "Motionblood documentation: motionblood/v1 schema overview, CLI commands, objects, animations, effects, timelines, camera, native 3D, diagnostics and performance.",
  alternates: { canonical: "/docs" },
};

const cli = `motionblood check    PROJECT [--var k=v ...] [--strict|--permissive]
motionblood info     PROJECT [--var k=v ...]
motionblood assets   PROJECT [--var k=v ...]
motionblood frame    PROJECT [--time 1.5s] [--composition ID|--timeline ID]
                     [--format png|jpg|ppm] [--output out.png]
motionblood render   PROJECT [--output DIR] [--mp4] [--format png|ppm|jpg]
                     [--composition ID|--timeline ID] [--var k=v ...]
motionblood snapshot PROJECT [--at "0,1.5s,3s" | --range 0s,4s --samples N]
                     [--output DIR] [--format png|jpg|ppm]
motionblood lint     PROJECT [--strict] [--json]
motionblood doctor   [PROJECT]
motionblood docs     [schema|objects|effects|expressions|variables|camera|3d|lint|cli]`;

const yaml = `schema: motionblood/v1
project:
  name: "Hello Motionblood"
  settings:
    width: 1280
    height: 720
    fps: 30
    duration: 4s
    background: "#080104"
compositions:
  - id: main
    camera:
      animate:
        - {property: camera.zoom, from: 1.0, to: 1.08, start: 0s, duration: 4s, easing: ease-in-out}
    layers:
      - id: stage
        objects:
          - id: orb
            type: circle
            anchor: center
            position: [640, 360]
            size: [160, 160]
            style:
              gradient:
                type: radial
                stops:
                  - {offset: 0.0, color: "#ff5c73"}
                  - {offset: 1.0, color: "#ff2442"}
            animations:
              - {preset: pop-in, start: 0s, duration: 0.6s}`;

const sections = [
  ["Objects", "rect, rounded-rect, circle, ellipse, line, polygon, star, path (full SVG flattening incl. arcs), svg files, text, image, sprite, group, component instance, plus mesh and light for native 3D."],
  ["Styles", "Solid, linear and radial gradients, checker/stripes patterns, layered strokes, dash, caps/joins, 14 blend modes and clip_path."],
  ["Animation", "Tweens, keyframes, presets (fade-in/out, slide-in-*, pop-in, pulse, spin, bounce-in, shake), repeat/yoyo/reverse/delay, add/multiply composition, deterministic expression language with let/fn/if/else, noise, hash and fbm."],
  ["Effects", "gaussian_blur, glow, vignette, grain, pixelate, exposure, contrast, hue_saturation, chromatic_aberration, wave_distortion; per-object shadow/glow on vector shapes."],
  ["Timelines", "Multiple compositions, tracks, clips with offset/speed/reverse/loop/ping-pong/hold/freeze, work_area, layer filters, nested timelines, asset and color clips."],
  ["Native 3D", "Perspective camera with fov, near/far, sky, bloom and exposure; sphere/box/plane/ring/disc/cylinder/cone/torus/inline meshes; procedural materials sun/earth/mars/bands/rings/rock/noise/backdrop/floor; point/directional/ambient lights."],
  ["Diagnostics", "E001 unknown key (strict), E002 schema must be motionblood/v1, E030 unknown component, E032 missing required prop, E090 effect missing param, E110 unknown variable, E111 bad camera zoom; MB114/MB201/MB301 warnings/limits."],
  ["AI Agent Skill", "Complete installable skill at sabine33/motionblood-video: SKILL.md, cheatsheet, cookbook, troubleshooting, 3D guide and full-schema sample. Auto-synced from this repo."],
];

export default function DocsPage() {
  return (
    <div className="wrap">
      <div className="page-head">
        <span className="eyebrow"><span className="eyebrow-dot" /> Documentation</span>
        <h1>Motionblood docs.</h1>
        <p>Motionblood reads one MotionScript YAML file (<span className="mono">schema: motionblood/v1</span>) and renders deterministic frames, MP4s and a native CPU 3D pass. Built-in docs: <span className="mono">motionblood docs &lt;topic&gt;</span>.</p>
      </div>
      <div className="detail-grid">
        <div>
          <div className="section-kicker">CLI contract</div>
          <CodeBlock code={cli} copy />
          <div className="section-kicker" style={{ marginTop: 26 }}>Minimal project</div>
          <CodeBlock code={yaml} copy />
          <div className="grid-2" style={{ marginTop: 26 }}>
            {sections.map(([title, body]) => (
              <div className="card" key={title}><h3>{title}</h3><p>{body}</p></div>
            ))}
          </div>
        </div>
        <aside>
          <div className="card">
            <h3>Quick links</h3>
            <div style={{ display: "grid", gap: 8, marginTop: 8 }}>
              <Link href="/tutorials/first-yaml-video" className="section-link">→ Your first YAML video</Link>
              <Link href="/tutorials/install-the-skill" className="section-link">→ Install the AI skill</Link>
              <Link href="/tutorials/native-3d" className="section-link">→ Build a native 3D scene</Link>
              <Link href="/examples" className="section-link">→ Examples made with MotionBlood</Link>
              <Link href="/tutorials/debug-and-ship" className="section-link">→ Debug diagnostics</Link>
            </div>
          </div>
          <div className="card" style={{ marginTop: 16 }}>
            <h3>Performance</h3>
            <p>~10–22 ms/frame at 640×360 on a 2-core CPU (demo with camera, gradient, star, expression orbit, text, vignette + grain). PPM frames are the fast path for MP4 encoding.</p>
          </div>
          <div className="card" style={{ marginTop: 16 }}>
            <h3>Source &amp; releases</h3>
            <p><a className="section-link" href="https://github.com/sabine33/MotionBlood" target="_blank" rel="noreferrer">github.com/sabine33/MotionBlood ↗</a></p>
            <p style={{ marginTop: 8 }}><a className="section-link" href="https://github.com/sabine33/MotionBlood/releases/tag/v1.0.0" target="_blank" rel="noreferrer">Release v1.0.0 ↗</a></p>
          </div>
        </aside>
      </div>
      <div style={{ height: 60 }} />
    </div>
  );
}
