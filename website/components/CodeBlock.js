"use client";
import { useState } from "react";

export default function CodeBlock({ code, className = "", copy = false }) {
  const [copied, setCopied] = useState(false);
  async function doCopy() {
    try { await navigator.clipboard.writeText(code); setCopied(true); setTimeout(() => setCopied(false), 1500); } catch {}
  }
  return (
    <pre className={"codeblock " + className + (copy ? " with-copy" : "")}>
      {copy && <button className="copy-btn" onClick={doCopy}>{copied ? "copied ✓" : "copy"}</button>}
      <code>{code}</code>
    </pre>
  );
}
