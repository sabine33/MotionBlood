import Link from "next/link";
import { site } from "@/lib/site";

export default function Footer() {
  return (
    <footer>
      <div className="wrap">
        <div className="footer-grid">
          <div>
            <Link href="/" className="brand"><span className="brand-mark" /><span>Motion<em>Blood</em></span></Link>
            <p style={{ marginTop: 12, maxWidth: 340 }}>
              Declarative YAML video-as-code engine built on Blood. Turn version-controlled YAML specs into deterministic MP4s at native Blood speed.
            </p>
          </div>
          <div>
            <h4>Product</h4>
            <Link href="/examples">Examples</Link>
            <Link href="/tutorials">Tutorials</Link>
            <Link href="/docs">Docs &amp; schema</Link>
            <Link href="/install">Install AI skill</Link>
          </div>
          <div>
            <h4>Open source</h4>
            <a href={site.github} target="_blank" rel="noreferrer">Engine on GitHub</a>
            <a href={site.skillRepo} target="_blank" rel="noreferrer">Skill repo</a>
            <a href={site.release} target="_blank" rel="noreferrer">Release v1.0.0</a>
          </div>
          <div>
            <h4>Topics</h4>
            <span className="mono" style={{ fontSize: 12, lineHeight: 1.9 }}>blood-lang · video-as-code · yaml · video-rendering · cli · motion-graphics · ai-agents · deterministic-video</span>
          </div>
        </div>
        <div className="footer-bottom">
          <span>© 2026 MotionBlood contributors · MIT License</span>
          <span>A fast video rendering engine made with Blood.</span>
        </div>
      </div>
    </footer>
  );
}
