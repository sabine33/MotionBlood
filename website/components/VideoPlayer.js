"use client";
export default function VideoPlayer({ src, poster, autoPlay = false, muted = false, label }) {
  return (
    <div className="video-frame">
      {label && <span className="video-badge">{label}</span>}
      <video
        src={src}
        poster={poster}
        controls
        playsInline
        preload="metadata"
        autoPlay={autoPlay}
        muted={muted}
        loop={autoPlay}
      />
    </div>
  );
}
