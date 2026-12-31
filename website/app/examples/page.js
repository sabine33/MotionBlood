import ExamplesGrid from "@/components/ExamplesGrid";
import { examples } from "@/lib/examples";

export const metadata = {
  title: "Examples — made with Motionblood",
  description: "Watch and inspect films made with MotionBlood: Lumen, Orbital, Afterglow, Wander, the native 3D Solar System, the 30s intro film and more. Every example is an open YAML project.",
  alternates: { canonical: "/examples" },
};

export default function ExamplesPage() {
  return (
    <div className="wrap">
      <div className="page-head">
        <span className="eyebrow"><span className="eyebrow-dot" /> Made with MotionBlood</span>
        <h1>Examples authored in YAML.</h1>
        <p>Every film and project below is a complete <span className="mono">video.yaml</span> rendered by MotionBlood. Open one to watch it, read the YAML and copy the render command.</p>
      </div>
      <ExamplesGrid examples={examples} />
      <div style={{ height: 60 }} />
    </div>
  );
}
