# Motionblood website (Next.js · Vercel)

Full dynamic, SEO-focused marketing site for **Motionblood — Declarative YAML
Video-as-Code Engine Built on Blood**.

## Pages

- `/` — hero with primary **Install the skill** panel (npx / git / curl tabs),
  autoplaying 30s intro film, red brand system, Made with MotionBlood showcase,
  features, workflow, AI-agent section, tutorials, FAQ and JSON-LD.
- `/examples` — searchable/filterable showcase grid (dynamic client filtering).
- `/examples/[slug]` — SSG detail pages with video players, posters, YAML
  preview, render command and GitHub links (10 examples).
- `/tutorials` + `/tutorials/[slug]` — 6 step-by-step tutorials with HowTo JSON-LD.
- `/docs` — CLI, minimal YAML, feature sections.
- `/install` — focused AI-agent skill install page.
- `/api/examples` — JSON API (static).
- `/sitemap.xml`, `/robots.txt`, `/opengraph-image`, `/llms.txt`.

## Run locally

```bash
cd website
npm install
npm run dev        # http://localhost:3000
npm run build      # production build
npm run start
```

## Deploy to Vercel

```bash
cd website
npx -y vercel@47.0.0 link --project motionblood --yes
npx -y vercel@47.0.0 deploy --prod --yes
```

Or import `sabine33/MotionBlood` in Vercel and set **Root Directory** to
`website`. The included `.github/workflows/deploy-website.yml` deploys
automatically when a `VERCEL_TOKEN` repository secret is configured.

Set `NEXT_PUBLIC_SITE_URL` to the final production domain for canonical URLs,
Open Graph URLs and sitemap entries (defaults to `https://motionblood.vercel.app`).

## Design system

- Red-focused dark palette (`#ff2442` primary, `#ff5c73` secondary, `#ffd6dc`
  pink text, near-black `#070204` background).
- Local fonts via `next/font/local`: Unbounded ExtraBold (display),
  SpaceGrotesk Medium (body), SpaceMono (code).
- Zero external font/CDN dependencies — builds offline.
