# Stargazer Atlas Workflow

Use this reference for end-to-end atlas work that touches data generation, static pages, GitHub Pages, README links, and deployment verification.

## 1. Intake

Confirm or infer:

- Target repo: `owner/name`.
- Publishing repo and route, for example `owner.github.io` plus `/ProjectName/`.
- README files that should link to the atlas.
- Visual direction, language, and political/map notices required by the user.
- Whether the target site is plain static HTML, Astro, Vite, React, or another framework.

Prefer the host site's existing build and deployment conventions. Do not redesign the homepage when the user only wants a new atlas route.

## 2. Data

Generate data with:

```bash
GITHUB_TOKEN=$(gh auth token) python3 scripts/build_stargazer_atlas.py \
  --repo OWNER/REPO \
  --output public/ProjectName/data.js
```

The generated data must be safe to publish:

- Keep aggregate counts: total stars, located count, school/company counts, country counts, city coordinates, and ranked institution counts.
- Do not publish raw logins, profile names, avatar URLs, profile URLs, or raw profile JSON.
- Use `--profiles-json` for fixture tests and offline validation.

Validate with:

```bash
python3 scripts/validate_atlas_output.py public/ProjectName/data.js
```

## 3. Page

Copy `assets/static-page-template/` to the destination route. Customize:

- Title, subtitle, stats labels, footer, and repository links.
- Color palette, typography, layout, animations, and map center.
- Ranking tabs for cities, schools, and companies.
- Responsive layout for desktop and mobile.

Keep the page self-contained when possible. If using ECharts CDN scripts, verify the site policy permits external scripts.

## 4. GitHub Pages

For GitHub Actions Pages deployment:

1. Checkout.
2. Install site dependencies.
3. Refresh atlas data with `GITHUB_TOKEN`.
4. Run content validation.
5. Build site.
6. Upload Pages artifact.
7. Deploy Pages.

For Astro/Vite sites, refresh atlas data before `npm run build`.

## 5. README Links

Add the atlas link to every README variant the user requested. Use the final public URL, not a local path.

Example:

```markdown
[Stargazer Atlas](https://owner.github.io/ProjectName/)
```

## 6. Verification

Before completion:

- Run the atlas generator.
- Run `validate_atlas_output.py`.
- Run the host site's validation and production build.
- Serve the built site locally and capture at least one desktop screenshot.
- Verify the live URL returns HTTP 200 after push.
- Verify the live HTML contains the expected route text and data script reference.
- Confirm the git working tree is clean and local/remote branch counts are `0 0`.
