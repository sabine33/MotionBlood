import Link from "next/link";
export default function NotFound() {
  return (
    <div className="wrap" style={{ padding: "120px 24px", textAlign: "center" }}>
      <div className="section-kicker">404</div>
      <h1 style={{ fontFamily: "var(--font-display)", fontSize: 48 }}>Frame not found.</h1>
      <p style={{ color: "var(--muted)" }}>That timeline clip does not exist.</p>
      <Link href="/" className="btn btn-primary">Back to Motionblood</Link>
    </div>
  );
}
