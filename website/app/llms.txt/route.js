import { site } from "@/lib/site";
import { examples } from "@/lib/examples";
import { tutorials } from "@/lib/tutorials";

export const dynamic = "force-static";

export function GET() {
  const body = `# Motionblood\n\n> Motionblood — Declarative YAML Video-as-Code Engine Built on Blood. ${site.tagline} ${site.subline}\n\n## Install AI skill\n\n\`\`\`bash\nnpx skills add sabine33/motionblood-video\n\`\`\`\n\nSkill repo: ${site.skillRepo}\nEngine repo: ${site.github}\n\n## Docs\n- ${site.url}/docs\n- ${site.url}/install\n- ${site.url}/tutorials\n- ${site.url}/examples\n\n## Examples\n${examples.map((e) => `- ${e.title}: ${site.url}/examples/${e.slug} — ${e.summary}`).join("\n")}\n\n## Tutorials\n${tutorials.map((t) => `- ${t.title}: ${site.url}/tutorials/${t.slug}`).join("\n")}\n\n## Keywords\n${site.keywords.join(", ")}\n`;
  return new Response(body, { headers: { "Content-Type": "text/plain; charset=utf-8" } });
}
