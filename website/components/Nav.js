"use client";
import Link from "next/link";
import { useState } from "react";

export default function Nav() {
  const [open, setOpen] = useState(false);
  return (
    <header className="nav">
      <div className="wrap nav-inner">
        <Link href="/" className="brand" onClick={() => setOpen(false)}>
          <span className="brand-mark" />
          <span>Motion<em>Blood</em></span>
        </Link>
        <button className="nav-toggle" aria-label="Toggle menu" onClick={() => setOpen(!open)}>☰</button>
        <nav className={"nav-links" + (open ? " open" : "")} onClick={() => setOpen(false)}>
          <Link href="/examples">Examples</Link>
          <Link href="/tutorials">Tutorials</Link>
          <Link href="/docs">Docs</Link>
          <Link href="/install">Install skill</Link>
          <a href="https://github.com/sabine33/MotionBlood" target="_blank" rel="noreferrer">GitHub</a>
          <Link href="/install" className="nav-cta">Install skill ✦</Link>
        </nav>
      </div>
    </header>
  );
}
