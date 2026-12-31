import { ImageResponse } from "next/og";

export const alt = "Motionblood — Declarative YAML Video-as-Code Engine Built on Blood";
export const size = { width: 1200, height: 630 };
export const contentType = "image/png";

export default function Image() {
  return new ImageResponse(
    (
      <div style={{ width: "100%", height: "100%", display: "flex", flexDirection: "column", justifyContent: "center", padding: "64px 72px", background: "linear-gradient(135deg, #070204 0%, #22050c 62%, #5c0a18 100%)", color: "#f8fafc", fontFamily: "sans-serif" }}>
        <div style={{ fontSize: 24, letterSpacing: 6, color: "#ff5c73", marginBottom: 18 }}>DECLARATIVE YAML · VIDEO-AS-CODE · DETERMINISTIC</div>
        <div style={{ display: "flex", fontSize: 108, fontWeight: 900, letterSpacing: -2, lineHeight: 1 }}><span>Motion</span><span style={{ color: "#ff2442" }}>blood</span></div>
        <div style={{ fontSize: 34, color: "#ffd6dc", marginTop: 20 }}>Turn version-controlled YAML specs into deterministic MP4s at native Blood speed.</div>
        <div style={{ fontSize: 24, color: "#ff9aa8", marginTop: 28 }}>2D + native 3D · schema motionblood/v1 · AI-agent skill · MIT</div>
      </div>
    ),
    size
  );
}
