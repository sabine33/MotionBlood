import Link from "next/link";
import { notFound } from "next/navigation";
import { examples, getExample } from "@/lib/examples";
import VideoPlayer from "@/components/VideoPlayer";
import CodeBlock from "@/components/CodeBlock";

export function generateStaticParams() {
  return examples.map((e) => ({ slug: e.slug }));
}

export async function generateMetadata({ params }) {
  const { slug } = await params;
  const ex = getExample(slug);
  if (!ex) return {};
  return {
    title: `${ex.title} — made with Motionblood`,
    description: `${ex.summary} Watch the film, read the motionblood/v1 YAML and copy the render command.`,
    alternates: { canonical: `/examples/${ex.slug}` },
    openGraph: {
      title: `${ex.title} — made with Motionblood`,
      description: ex.summary,
      images: [ex.poster],
      type: "video.other",
    },
  };
}

export default async function ExamplePage({ params }) {
  const { slug } = await params;
  const ex = getExample(slug);
  if (!ex) notFound();
  const related = examples.filter((e) => e.slug !== ex.slug).slice(0, 4);
  return (
    <div className="wrap">
      <div className="page-head">
        <Link href="/examples" className="section-link">← All examples</Link>
        <div style={{ marginTop: 16 }}><span className="tag">{ex.tag}</span></div>
        <h1>{ex.title}</h1>
        <p>{ex.summary}</p>
      </div>
      <div className="detail-grid">
        <div>
          {ex.video ? (
            <VideoPlayer src={ex.video} poster={ex.poster} label="Rendered with MotionBlood" />
          ) : (
            <div className="detail-media"><img src={ex.poster} alt={ex.title} /></div>
          )}
          <div style={{ marginTop: 18 }}>
            <div className="section-kicker">Render command</div>
            <CodeBlock code={ex.command} copy />
          </div>
          <div style={{ marginTop: 18 }}>
            <div className="section-kicker">Source YAML preview</div>
            <CodeBlock code={ex.yaml} copy />
          </div>
        </div>
        <aside>
          <div className="card">
            <h3>What it shows</h3>
            <ul className="list-check">
              {ex.shows.map((s) => <li key={s}>{s}</li>)}
            </ul>
            <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginTop: 18 }}>
              <a className="btn btn-primary" href={ex.source} target="_blank" rel="noreferrer">Full YAML on GitHub ↗</a>
            </div>
          </div>
          <div className="card" style={{ marginTop: 16 }}>
            <h3>Run it yourself</h3>
            <p style={{ marginBottom: 10 }}>Install the motionblood binary and render this project locally.</p>
            <CodeBlock code={"git clone https://github.com/sabine33/MotionBlood.git\ncd MotionBlood\nblood build -o motionblood"} />
          </div>
          <div className="card" style={{ marginTop: 16 }}>
            <h3>More examples</h3>
            <div style={{ display: "grid", gap: 8, marginTop: 8 }}>
              {related.map((r) => <Link key={r.slug} href={`/examples/${r.slug}`} style={{ color: "var(--red-2)", fontSize: 14 }}>→ {r.title}</Link>)}
            </div>
          </div>
        </aside>
      </div>
      <div style={{ height: 60 }} />
    </div>
  );
}
