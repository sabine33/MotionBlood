"use client";
import Link from "next/link";
import { useState } from "react";

export default function ExamplesGrid({ examples }) {
  const tags = ["All", ...Array.from(new Set(examples.map((e) => e.tag)))];
  const [tag, setTag] = useState("All");
  const [q, setQ] = useState("");
  const shown = examples.filter((e) => (tag === "All" || e.tag === tag) && (e.title + " " + e.summary + " " + e.shows.join(" ")).toLowerCase().includes(q.toLowerCase()));
  return (
    <>
      <div className="filters">
        {tags.map((t) => <button key={t} className={"filter" + (tag === t ? " active" : "")} onClick={() => setTag(t)}>{t}</button>)}
        <input aria-label="Search examples" placeholder="Search examples…" value={q} onChange={(e) => setQ(e.target.value)} style={{ marginLeft: "auto", background: "#0b0205", border: "1px solid var(--line)", color: "var(--text)", borderRadius: 999, padding: "7px 13px", fontFamily: "var(--font-mono)", fontSize: 12, outline: "none", minWidth: 180 }} />
      </div>
      <div className="showcase-grid">
        {shown.map((e, i) => (
          <Link key={e.slug} href={`/examples/${e.slug}`} className={"showcase-card" + (i === 0 && tag === "All" && !q ? " wide" : "")}>
            <img src={e.poster} alt={e.title} loading="lazy" />
            {e.video && <span className="play-pill">▶ play</span>}
            <div className="showcase-body">
              <div><h3>{e.title}</h3><p>{e.summary}</p></div>
              <span className="tag">{e.tag}</span>
            </div>
          </Link>
        ))}
      </div>
    </>
  );
}
