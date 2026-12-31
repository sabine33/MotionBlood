import Link from "next/link";
import InstallBox from "@/components/InstallBox";
import VideoPlayer from "@/components/VideoPlayer";
import CodeBlock from "@/components/CodeBlock";
import { examples } from "@/lib/examples";
import { tutorials } from "@/lib/tutorials";
import { site, features, steps, faqs } from "@/lib/site";

export const metadata = {
  title: site.title,
  description: site.description,
  alternates: { canonical: "/" },
};

export default function Home() {
  const showcase = examples.filter((e) => ["lumen", "orbital", "afterglow", "wander", "solar-system", "intro"].includes(e.slug));
  return (
    <>
      <section className="hero">
        <div className="wrap hero-grid">
          <div>
            <span className="eyebrow"><span className="eyebrow-dot" /> Open source · MIT · v{site.version}</span>
            <h1 className="hero-title">Motion<span>blood</span> — Declarative YAML Video-as-Code Engine Built on Blood</h1>
            <p className="hero-tag">Turn version-controlled YAML specs into deterministic MP4s at native Blood speed.</p>
            <p className="hero-sub">Also a <strong>fast video rendering engine made with Blood</strong> — no GPU, no browser, no Node. 2D motion graphics, VFX, timelines, camera moves and native 3D from one <span className="mono">video.yaml</span>.</p>
            <div className="install-hero">
              <InstallBox />
            </div>
            <div className="hero-actions">
              <a href="/examples" className="btn btn-primary">▶ Watch made-with-MotionBlood films</a>
              <a href={site.github} target="_blank" rel="noreferrer" className="btn btn-ghost">Engine on GitHub ↗</a>
            </div>
            <div className="hero-meta">
              <span><b>schema</b> motionblood/v1</span>
              <span><b>binary</b> motionblood</span>
              <span><b>2D + 3D</b> deterministic CPU</span>
              <span><b>AI agents</b> skill auto-synced</span>
            </div>
          </div>
          <div className="hero-media">
            <VideoPlayer src="/media/intro.mp4" poster="/media/intro-poster.jpg" autoPlay muted label="▶ 30s intro · rendered with MotionBlood" />
            <div className="video-caption">
              <span>30s intro film · Speechify voice + SFX/VFX · authored in one YAML file</span>
              <Link href="/examples/intro">Open film →</Link>
            </div>
          </div>
        </div>
      </section>

      <div className="red-strip">
        <div className="wrap red-strip-inner">
          <strong>A fast video rendering engine <em>made with Blood</em>.</strong>
          <span>Deterministic frames · MP4 · native 3D · AI-agent skill · MIT licensed</span>
          <a className="btn btn-primary" href={site.skillRepo} target="_blank" rel="noreferrer">Install the skill ↗</a>
        </div>
      </div>

      <section id="showcase">
        <div className="wrap">
          <div className="section-head">
            <div>
              <div className="section-kicker">Made with MotionBlood</div>
              <h2>Films authored as YAML.<br />Rendered by the engine.</h2>
              <p className="section-lead">Original shorts built to exercise the upper end of MotionScript: procedural typography, layered compositing, math-driven motion, camera moves, vector illustration, native CPU 3D and the 30-second intro.</p>
            </div>
            <Link href="/examples" className="section-link">All examples →</Link>
          </div>
          <div className="showcase-grid">
            {showcase.map((e, i) => (
              <Link key={e.slug} href={`/examples/${e.slug}`} className={"showcase-card" + (i === 0 || i === showcase.length - 1 ? " wide" : "")}>
                <img src={e.poster} alt={`${e.title} — made with MotionBlood`} loading={i < 2 ? "eager" : "lazy"} />
                {e.video && <span className="play-pill">▶ play</span>}
                <div className="showcase-body">
                  <div>
                    <h3>{e.title}</h3>
                    <p>{e.summary}</p>
                  </div>
                  <span className="tag">{e.tag}</span>
                </div>
              </Link>
            ))}
          </div>
        </div>
      </section>

      <section id="features" style={{ paddingTop: 26 }}>
        <div className="wrap">
          <div className="section-head">
            <div>
              <div className="section-kicker">Why Motionblood</div>
              <h2>Video-as-code without the runtime bloat.</h2>
              <p className="section-lead">One native binary written in Blood. No browser, no GPU, no Node. Generate frames or MP4 on any plain CPU.</p>
            </div>
          </div>
          <div className="grid-3">
            {features.map((f) => (
              <div className="card" key={f.title}>
                <div className="feature-icon">{f.icon}</div>
                <h3>{f.title}</h3>
                <p>{f.body}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <section id="how" style={{ paddingTop: 26 }}>
        <div className="wrap">
          <div className="section-head">
            <div>
              <div className="section-kicker">How it works</div>
              <h2>Write once. Validate fast. Render deterministic.</h2>
            </div>
            <Link href="/docs" className="section-link">Schema &amp; CLI docs →</Link>
          </div>
          <div className="steps">
            {steps.map((s) => (
              <div className="card" key={s.n}>
                <div className="step-num">{s.n} / {s.title.toUpperCase()}</div>
                <h3>{s.title}</h3>
                <p style={{ marginBottom: 12 }}>{s.body}</p>
                <CodeBlock code={s.code} />
              </div>
            ))}
          </div>
        </div>
      </section>

      <section id="agents" style={{ paddingTop: 26 }}>
        <div className="wrap grid-2" style={{ alignItems: "center" }}>
          <div>
            <div className="section-kicker">For AI agents</div>
            <h2>Install the skill. Describe the video. Ship the MP4.</h2>
            <p className="section-lead" style={{ marginBottom: 18 }}>
              The <strong>motionblood-video</strong> skill teaches OpenCode, Claude Code, Codex, Cursor, Gemini CLI and any Agent Skills harness the entire MotionBlood language — plan-first workflow, cheatsheet, cookbook, 3D guide, troubleshooting and full-schema sample.
            </p>
            <ul className="list-check">
              <li>Plan-first workflow that avoids wasted renders</li>
              <li>Complete schema motionblood/v1 reference + defaults</li>
              <li>Copy-paste recipes and diagnostics E001–E111 / MB201 / MB301</li>
              <li>Auto-synced from this repository every 15 minutes</li>
            </ul>
            <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginTop: 20 }}>
              <a className="btn btn-primary" href={site.skillRepo} target="_blank" rel="noreferrer">motionblood-video repo ↗</a>
              <Link className="btn btn-ghost" href="/tutorials/install-the-skill">Install tutorial</Link>
            </div>
          </div>
          <div>
            <InstallBox compact />
            <div style={{ marginTop: 16 }}>
              <CodeBlock code={"# then ask your agent:\n\"Create a 15s red launch film from video.yaml\n with kinetic type, a 3D orb and a final CTA. Render MP4.\""} />
            </div>
          </div>
        </div>
      </section>

      <section id="tutorials" style={{ paddingTop: 26 }}>
        <div className="wrap">
          <div className="section-head">
            <div>
              <div className="section-kicker">Tutorials</div>
              <h2>Learn Motionblood step by step.</h2>
              <p className="section-lead">From installing the agent skill to building native 3D scenes and debugging blank frames.</p>
            </div>
            <Link href="/tutorials" className="section-link">All tutorials →</Link>
          </div>
          <div className="grid-3">
            {tutorials.map((t) => (
              <Link key={t.slug} href={`/tutorials/${t.slug}`} className="card">
                <div style={{ display: "flex", justifyContent: "space-between", gap: 10, marginBottom: 10 }}>
                  <span className="tag">{t.tag}</span>
                  <span className="mono" style={{ fontSize: 11, color: "var(--dim)" }}>{t.minutes} min</span>
                </div>
                <h3>{t.title}</h3>
                <p>{t.excerpt}</p>
              </Link>
            ))}
          </div>
        </div>
      </section>

      <section id="install" style={{ paddingTop: 26 }}>
        <div className="wrap">
          <div className="card install-final" style={{ padding: "34px 30px", borderColor: "var(--line-strong)", background: "linear-gradient(135deg, rgba(255,36,66,.14), rgba(18,5,10,.92) 55%)" }}>
            <div>
              <div className="section-kicker">One command</div>
              <h2>Make your AI agent a MotionBlood director.</h2>
              <p className="section-lead">Install the skill once; it stays in sync with new schema capabilities, recipes and fixes.</p>
            </div>
            <div>
              <CodeBlock code={"npx skills add sabine33/motionblood-video"} copy />
              <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginTop: 14 }}>
                <a className="btn btn-primary" href={site.skillRepo} target="_blank" rel="noreferrer">Install skill ↗</a>
                <Link className="btn btn-ghost" href="/install">All install methods</Link>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section id="faq" style={{ paddingTop: 26 }}>
        <div className="wrap">
          <div className="section-head">
            <div>
              <div className="section-kicker">FAQ</div>
              <h2>Questions, answered.</h2>
            </div>
          </div>
          <div className="grid-2">
            {faqs.map((f) => (
              <details className="faq" key={f.q}>
                <summary>{f.q}</summary>
                <p>{f.a}</p>
              </details>
            ))}
          </div>
        </div>
      </section>
    </>
  );
}
