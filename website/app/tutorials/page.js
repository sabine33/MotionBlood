import Link from "next/link";
import { tutorials } from "@/lib/tutorials";

export const metadata = {
  title: "Tutorials — Motionblood YAML video engine",
  description: "Step-by-step Motionblood tutorials: install the AI-agent skill, write your first YAML video, kinetic typography and VFX, timelines and camera moves, native 3D, and debugging diagnostics.",
  alternates: { canonical: "/tutorials" },
};

export default function TutorialsPage() {
  return (
    <div className="wrap">
      <div className="page-head">
        <span className="eyebrow"><span className="eyebrow-dot" /> Tutorials</span>
        <h1>Learn Motionblood, from first render to native 3D.</h1>
        <p>Short, practical guides with copy-paste YAML and CLI commands. Start with the agent skill, then build scenes, timelines, VFX and 3D.</p>
      </div>
      <div className="grid-2">
        {tutorials.map((t) => (
          <Link key={t.slug} href={`/tutorials/${t.slug}`} className="card">
            <div style={{ display: "flex", justifyContent: "space-between", gap: 10, marginBottom: 10 }}>
              <span className="tag">{t.tag}</span>
              <span className="mono" style={{ fontSize: 11, color: "var(--dim)" }}>{t.level} · {t.minutes} min</span>
            </div>
            <h3>{t.title}</h3>
            <p>{t.excerpt}</p>
            <span className="section-link" style={{ display: "inline-block", marginTop: 12 }}>Read tutorial →</span>
          </Link>
        ))}
      </div>
      <div style={{ height: 60 }} />
    </div>
  );
}
