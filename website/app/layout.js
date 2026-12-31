import localFont from "next/font/local";
import "./globals.css";
import Nav from "@/components/Nav";
import Footer from "@/components/Footer";
import { site } from "@/lib/site";

const display = localFont({ src: "./fonts/Unbounded-ExtraBold.ttf", variable: "--font-display", display: "swap", weight: "800" });
const body = localFont({ src: "./fonts/SpaceGrotesk-Medium.ttf", variable: "--font-body", display: "swap", weight: "500" });
const mono = localFont({ src: "./fonts/SpaceMono-Regular.ttf", variable: "--font-mono", display: "swap", weight: "400" });

export const metadata = {
  metadataBase: new URL(site.url),
  title: {
    default: site.title,
    template: "%s · Motionblood",
  },
  description: site.description,
  keywords: site.keywords,
  authors: [{ name: "MotionBlood contributors", url: site.github }],
  creator: "MotionBlood contributors",
  publisher: "MotionBlood",
  alternates: { canonical: "/" },
  robots: { index: true, follow: true, googleBot: { index: true, follow: true, "max-image-preview": "large", "max-snippet": -1, "max-video-preview": -1 } },
  openGraph: {
    type: "website",
    siteName: site.brand,
    url: site.url,
    title: site.title,
    description: site.description,
    images: [{ url: "/opengraph-image", width: 1200, height: 630, alt: "Motionblood — Declarative YAML Video-as-Code Engine Built on Blood" }],
    locale: "en_US",
  },
  twitter: {
    card: "summary_large_image",
    title: site.title,
    description: site.description,
    images: ["/opengraph-image"],
  },
  icons: { icon: "/favicon.svg" },
  category: "technology",
};

export default function RootLayout({ children }) {
  const ld = {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "SoftwareApplication",
        "@id": `${site.url}/#software`,
        name: "Motionblood",
        alternateName: ["MotionBlood", "MotionBlood Engine", "MotionScript"],
        applicationCategory: "MultimediaApplication",
        applicationSubCategory: "Video Renderer",
        operatingSystem: "Linux, macOS, Windows",
        description: site.description,
        url: site.url,
        downloadUrl: site.release,
        softwareVersion: site.version,
        license: "https://github.com/sabine33/MotionBlood/blob/main/LICENSE",
        isAccessibleForFree: true,
        offers: { "@type": "Offer", price: "0", priceCurrency: "USD" },
        programmingLanguage: "Blood",
        featureList: ["Declarative YAML video-as-code", "Deterministic MP4 rendering", "2D motion graphics and VFX", "Native CPU 3D renderer", "AI agent skill for coding agents"],
        keywords: site.keywords.join(", "),
      },
      {
        "@type": "WebSite",
        "@id": `${site.url}/#website`,
        url: site.url,
        name: "Motionblood",
        description: site.description,
        publisher: { "@id": `${site.url}/#org` },
      },
      {
        "@type": "Organization",
        "@id": `${site.url}/#org`,
        name: "MotionBlood contributors",
        url: site.github,
        sameAs: [site.github, site.skillRepo],
      },
      {
        "@type": "FAQPage",
        "@id": `${site.url}/#faq`,
        mainEntity: [
          { "@type": "Question", name: "What is Motionblood?", acceptedAnswer: { "@type": "Answer", text: "Motionblood is a declarative YAML video-as-code engine built on Blood. It compiles one video.yaml (schema motionblood/v1) into deterministic PNG frames, MP4s and a native CPU 3D pass." } },
          { "@type": "Question", name: "Is Motionblood a fast video rendering engine?", acceptedAnswer: { "@type": "Answer", text: "Yes. Motionblood is a fast video rendering engine made with Blood, reaching ~10–22 ms per frame at 640×360 on a 2-core CPU with no GPU or browser." } },
          { "@type": "Question", name: "How do I install the Motionblood skill for AI agents?", acceptedAnswer: { "@type": "Answer", text: "Run npx skills add sabine33/motionblood-video or clone https://github.com/sabine33/motionblood-video into ~/.agents/skills/motionblood-video." } },
        ],
      },
    ],
  };
  return (
    <html lang="en">
      <body className={`${display.variable} ${body.variable} ${mono.variable}`}>
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(ld) }} />
        <Nav />
        <main>{children}</main>
        <Footer />
      </body>
    </html>
  );
}
