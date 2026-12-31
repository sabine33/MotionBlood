import InstallBox from "@/components/InstallBox";
import CodeBlock from "@/components/CodeBlock";
import { installMethods, site } from "@/lib/site";

export const metadata = {
  title: "Install the Motionblood AI agent skill",
  description: "Install the motionblood-video Agent Skill for OpenCode, Claude Code, Codex, Cursor and Gemini CLI. One command turns your AI agent into a MotionBlood YAML video director.",
  alternates: { canonical: "/install" },
};

export default function InstallPage() {
  return (
    <div className="wrap">
      <div className="page-head">
        <span className="eyebrow"><span className="eyebrow-dot" /> Install the skill</span>
        <h1>Give your AI agent superpowers for YAML video.</h1>
        <p>The <strong>motionblood-video</strong> skill is a self-contained Agent Skill: plan-first workflow, full schema motionblood/v1 reference, copy-paste recipes, native 3D guide, troubleshooting and a full-schema sample. Auto-synced from MotionBlood every 15 minutes.</p>
      </div>
      <div className="detail-grid">
        <div>
          <InstallBox />
          <div style={{ marginTop: 18 }}>
            <CodeBlock code={installMethods[0].command} copy />
          </div>
          <div className="card" style={{ marginTop: 18 }}>
            <h3>Works with any Agent Skills harness</h3>
            <p>OpenCode · Claude Code · Codex · Cursor · Gemini CLI · and any tool that loads <span className="mono">SKILL.md</span> + references. The repo also ships <span className="mono">.claude-plugin/plugin.json</span> and <span className="mono">marketplace.json</span>.</p>
          </div>
        </div>
        <aside>
          <div className="card">
            <h3>1. Install the motionblood binary</h3>
            <p style={{ marginBottom: 10 }}>Rendering needs Blood 0.0.25+ and ffmpeg for MP4.</p>
            <CodeBlock code={"curl -fsSLO https://github.com/anomalyco/blood/raw/HEAD/tools/install/install.sh\nsh install.sh --version 0.0.25\n\ngit clone https://github.com/sabine33/MotionBlood.git\ncd MotionBlood\nblood pkg fetch && blood build -o motionblood\n./motionblood doctor"} />
          </div>
          <div className="card" style={{ marginTop: 16 }}>
            <h3>2. Ask your agent</h3>
            <p style={{ marginBottom: 10 }}>Prompt in plain English — the skill drives check, lint, snapshot and render.</p>
            <CodeBlock code={"\"Make a 20s red product launch video with kinetic\ntypography, a 3D orb, VFX and a final CTA.\nCheck, lint, review a frame and render MP4.\""} />
          </div>
          <div className="card" style={{ marginTop: 16 }}>
            <h3>Links</h3>
            <p><a className="section-link" href={site.skillRepo} target="_blank" rel="noreferrer">github.com/sabine33/motionblood-video ↗</a></p>
            <p style={{ marginTop: 8 }}><a className="section-link" href="/tutorials/install-the-skill">Install tutorial →</a></p>
          </div>
        </aside>
      </div>
      <div style={{ height: 60 }} />
    </div>
  );
}
