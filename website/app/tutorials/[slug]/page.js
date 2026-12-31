import Link from "next/link";
import { notFound } from "next/navigation";
import { tutorials, getTutorial } from "@/lib/tutorials";
import CodeBlock from "@/components/CodeBlock";

export function generateStaticParams() {
  return tutorials.map((t) => ({ slug: t.slug }));
}

export async function generateMetadata({ params }) {
  const { slug } = await params;
  const t = getTutorial(slug);
  if (!t) return {};
  return {
    title: `${t.title} — Motionblood tutorial`,
    description: t.excerpt,
    alternates: { canonical: `/tutorials/${t.slug}` },
  };
}

export default async function TutorialPage({ params }) {
  const { slug } = await params;
  const t = getTutorial(slug);
  if (!t) notFound();
  const more = tutorials.filter((x) => x.slug !== t.slug).slice(0, 3);
  const ld = {
    "@context": "https://schema.org",
    "@type": "HowTo",
    name: t.title,
    description: t.excerpt,
    totalTime: `PT${t.minutes}M`,
    step: t.steps.map((s) => ({ "@type": "HowToStep", name: s.title, text: s.body })),
  };
  return (
    <div className="wrap">
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(ld) }} />
      <div className="page-head">
        <Link href="/tutorials" className="section-link">← All tutorials</Link>
        <div style={{ marginTop: 16, display: "flex", gap: 8 }}><span className="tag">{t.tag}</span><span className="tag">{t.level}</span><span className="tag">{t.minutes} min</span></div>
        <h1>{t.title}</h1>
        <p>{t.excerpt}</p>
      </div>
      <div className="tutorial-steps">
        {t.steps.map((s, i) => (
          <div className="tutorial-step" key={s.title}>
            <div className="step-num">STEP {String(i + 1).padStart(2, "0")}</div>
            <h3>{s.title}</h3>
            <p>{s.body}</p>
            <CodeBlock code={s.code} copy />
          </div>
        ))}
      </div>
      <div style={{ marginTop: 36 }}>
        <div className="section-kicker">Keep reading</div>
        <div className="grid-3" style={{ marginTop: 12 }}>
          {more.map((m) => (
            <Link key={m.slug} href={`/tutorials/${m.slug}`} className="card"><h3>{m.title}</h3><p>{m.excerpt}</p></Link>
          ))}
        </div>
      </div>
      <div style={{ height: 60 }} />
    </div>
  );
}
