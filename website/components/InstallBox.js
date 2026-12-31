"use client";
import { useState } from "react";
import { installMethods } from "@/lib/site";

export default function InstallBox({ compact = false }) {
  const [active, setActive] = useState(installMethods[0]);
  const [copied, setCopied] = useState(false);
  async function copy() {
    try {
      await navigator.clipboard.writeText(active.command);
      setCopied(true);
      setTimeout(() => setCopied(false), 1800);
    } catch {}
  }
  return (
    <div className="install">
      <div className="install-head">
        <div className="install-title">✦ Install the skill</div>
        <span className="tag">Main event</span>
      </div>
      <div className="install-tabs" role="tablist">
        {installMethods.map((m) => (
          <button key={m.id} role="tab" aria-selected={active.id === m.id} className={"install-tab" + (active.id === m.id ? " active" : "")} onClick={() => { setActive(m); setCopied(false); }}>
            {m.label}
          </button>
        ))}
      </div>
      <div className="install-cmd">
        <span className="prompt">$</span>
        <span>{active.command}</span>
        <button className="copy-btn" onClick={copy}>{copied ? "copied ✓" : "copy"}</button>
      </div>
      <p className="install-note">{active.note}</p>
      {!compact && (
        <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginTop: 14 }}>
          <a className="btn btn-primary" href="https://github.com/sabine33/motionblood-video" target="_blank" rel="noreferrer">Get the skill ↗</a>
          <a className="btn btn-ghost" href="/tutorials/install-the-skill">Install guide</a>
        </div>
      )}
    </div>
  );
}
