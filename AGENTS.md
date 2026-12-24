# AGENTS.md — Awesome AI Literacy Canada

Instructions for AI coding and curation agents working in this repository.

## 1. Project Purpose & Epistemic Red Lines

**Awesome AI Literacy Canada** is a plain-language, non-commercial, trilingual (`en-CA`, `fr-CA`, `zh-Hant`) AI literacy map for families, older adults, and community helpers in Canada.

These rules are non-negotiable:

- **Never fabricate human review.** Do not add `reviewed: YYYY-MM-DD`, `human: true`, or `class="ok"` on behalf of a human unless the user explicitly confirms a person opened, read, and verified the full page on that date. AI agents may gather candidates under Reference Sources, never promote them into verified counts.
- **Never lower the inclusion bar.** Every reviewed source must be free to read, open without an account, clear about its publisher, and safe to put in a parent's or older adult's hands. Reject paywalled articles, lead-capture PDFs, vendor pitches, and examples containing real family PII.
- **Preserve safety boundaries.** Never remove or soften:
  - The privacy red line (never paste names, photos, voices, school info, health records, addresses, or tax returns into AI tools).
  - The crisis disclaimer ("not a helpline — immediate danger: 911; Canadian Anti-Fraud Centre: 1-888-495-8501").
  - The personal-project disclaimer (maintained by Gainshin Hsiao / Joshua; does not represent McGill University or the ACT Research Group).

## 2. Trilingual Mirror Contract & Automated Checks

Every content change must remain synchronized across English (`en`), Canadian French (`fr`), and Traditional Chinese (`zh-Hant`).

### Files enforced by `scripts/check_entries.py`

1. `README.md`, `README.fr.md`, `README.zh-Hant.md`
2. `lists/parents.md`, `lists/parents.fr.md`, `lists/parents.zh-Hant.md`
3. `lists/kids.md`, `lists/kids.fr.md`, `lists/kids.zh-Hant.md`
4. `lists/self.md`, `lists/self.fr.md`, `lists/self.zh-Hant.md`
5. `handouts/README.md`, `handouts/README.fr.md`, `handouts/README.zh-Hant.md`

### Required entry format (reviewed items only)

```markdown
- **Title**
  - url: https://
  - source: Publisher — document title (date)
  - lang: en | fr | zh-Hant
  - reviewed: YYYY-MM-DD
  - canada: true | false
```

For reviewed PDF handouts in `handouts/README*.md`, replace `url` and `canada` with `file: <name>.pdf` and `human: true`.

- **Mirror parity:** All three language copies of a mirrored file must list the exact same URLs / files with identical `source`, `lang`, `reviewed`, and `canada` / `human` values.
- **Ordering:** Within every section, `canada: true` entries must appear before `canada: false`.
- **Freshness window:** Any `reviewed` date older than 365 days fails CI until a human re-opens and re-dates it.
- **Manual count line:** Update the `Human-reviewed so far` summary line in all three READMEs manually when reviewed counts change.

### Required verification before finishing edits

1. Run `python3 scripts/check_entries.py` and confirm exit code `0`.
2. Ensure every link in `**/*.md` resolves (CI runs `lychee --no-progress --verbose '**/*.md'` with `fail: true`). Do not link to unenabled GitHub Pages URLs inside Markdown files.
3. Keep `index.html`, `README*.md`, and `llms.txt` aligned on station lists, source counts, and review status.

## 3. Web Frontend & Design System (`index.html` & `handouts/`)

- **Offline-first, zero external requests:** `index.html` and `handouts/ai-literacy-handout-01-canada.html` must not load external fonts, CDNs, analytics, or third-party scripts. Embedded `Handout Display` (Barlow Condensed) and `Handout Text` (DM Sans) woff2 data URIs + system CJK fallbacks (`"Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif`) are self-contained.
- **Punctuation rule:** Always use a single em-dash (`—`, U+2014) across code, copy, and Markdown. Never use doubled em-dashes (two consecutive U+2014 characters).
- **Accessibility & older-adult readability:**
  - Maintain WCAG AA contrast (`>= 4.5:1`) on warm paper backgrounds (`--soft: #4d4745`, `--muted: #5c5652`, `--ink: #211b1b`, `--red: #a92c38`).
  - Keep `:lang(zh-Hant)` body copy `>= 16px` and active reading lists `18px`.
  - Respect `@media (prefers-reduced-motion: reduce)` — all choreography, route-drawing, and pulse animations must degrade cleanly to static full visibility.
  - Keep hash routing working across all station IDs (`#wording-*`, `#spotting-*`, `#scams-*`, `#tools-*`, `#setup-*`, `#privacy-*`, `#judge-*`, `#map-*`, `#progress-*`, `#rules-*`, `#help-*`).
- **Dynamic single source of truth in `index.html`:** The Library Reading Desk (`#progress-en`, `#progress-fr`, `#progress-zh`) dynamically builds its 19 index cards and counts from the 7 `.panel ul li` lists. When adding or removing a source in `index.html`, update the station `<li>` across all three languages and sync the static fallback count text in Hero, Map tail, and Desk heading.
- **Illustration baseline & hero background:**
  - Map illustrations in `handouts/assets/` (`02`–`06`, `08`, `09`) use `.a2`–`.a9` `aspect-ratio` crops with `object-fit: cover; object-position: top` to strip built-in ground lines so characters stand on a unified `#1d2b4f` `border-bottom`.
  - Responsive hero backdrops (`handouts/assets/hero-bg-desktop-1280/1920/2352.webp`, `handouts/assets/hero-bg-mobile-750/1080.webp`) are inlined directly in `index.html`. Do not break full-bleed framing or mobile `background-size: 100% auto`.

## 4. Repository Hygiene

Do not commit personal scratch, OS metadata, or exploratory reference artifacts into public branches (for example: `.DS_Store`, `scratch/`, `prototypes/`, `drafts/`, or unused image drafts outside active HTML references).
