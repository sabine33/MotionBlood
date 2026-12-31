import { examples } from "@/lib/examples";
import { tutorials } from "@/lib/tutorials";
import { site } from "@/lib/site";

export default function sitemap() {
  const base = site.url;
  const routes = ["", "/examples", "/tutorials", "/docs", "/install", "/llms.txt"];
  const now = new Date();
  return [
    ...routes.map((r) => ({ url: base + r, lastModified: now, changeFrequency: r === "" ? "weekly" : "monthly", priority: r === "" ? 1 : 0.8 })),
    ...examples.map((e) => ({ url: `${base}/examples/${e.slug}`, lastModified: now, changeFrequency: "monthly", priority: 0.7 })),
    ...tutorials.map((t) => ({ url: `${base}/tutorials/${t.slug}`, lastModified: now, changeFrequency: "monthly", priority: 0.7 })),
  ];
}
