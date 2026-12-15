# Portfolio site: notes for Claude

Read this first. It sums up everything done so far, so a new chat can pick up without redoing work.

## About Amanda
- Communication Design student at MassArt (BFA 2023–2027, minor in Business of Creative Industries). Lives between Boston and Laconia, NH.
- Designs in Figma; new to code and Git. Explain in short, plain steps with exact button names.
- Publishes with **GitHub Desktop → Push origin** (the terminal is not signed in to GitHub). Ask before pushing or publishing. Check "Current Repository" says **amhanssen.github.io** first (she also has an Intertwine repo).
- **Career focus: branding and UI/UX** (web design too). She enjoyed physical/print work (Gator Graphix) but it's her past, not her direction. Frame copy toward branding and UI/UX.
- **About page intro paragraph** is personal, not a job summary (job details belong in Experience). Resume summary also leads with branding and UI/UX. Current About text (Nov 2, 2026): "I've always loved making things people can see and touch, from signs to printed pieces. Now I'm focused on branding and UI/UX: shaping how a brand looks, and how people use it on screen." Don't claim she did installs at Gator unless she confirms.
- **No gradients.** She removed the blue (periwinkle) gradient at the top of pages after feedback that it reads as AI-made. Page tops are solid apricot `#FFEDD5` (`--sky` in `css/style.css`), in Figma and the share card too.
- Wants to save credits: keep answers short, batch changes, avoid extra screenshots and re-checks unless something looks off.

## Where things live
- **Live site:** https://amandahanssen.com (custom domain from GoDaddy, set by the `CNAME` file; old address https://amhanssen.github.io redirects. GitHub Pages, public repo `amhanssen/amhanssen.github.io`, branch `main`). Pages can sit in GitHub's queue a few minutes after a push.
- **Site folder:** `~/Documents/GitHub/amhanssen.github.io`
- **Figma:** file `RTCuHNsYRQknTtg1j0gi1X` ("Portfolio"). Page "Portfolio" has Home, About, Personal, all case studies (desktop + phone), the resume frame ("Resume — Letter"), share card, and components (Nav, Footer, Monogram). Page "Archive (removed projects)" has Through Monet, LRMHC and Recipe cards. Figma case studies are the *older, shorter* versions; the website has the detailed ones.
- **Source files:** `~/Desktop/Classes` (class work, ~19 GB), `~/Documents/Portfoilo` (Gator, personal work, photos), old site https://amhanssen.myportfolio.com (week-by-week write-ups).
- **Resume:** `files/resume.html` is the source. Print it to PDF with headless Chrome and copy to `files/Amanda-Hanssen-Resume.pdf` and `~/Documents/Amanda Hanssen Resume.pdf`. Must stay one page with no widows/orphans. Summary is upright DM Sans (she found italic hard to read). Dec 2, 2026: added a Projects block (Intertwine, on the App Store) to the right column; Other Experience moved to the left column as short entries (title, place, dates; their one-line bullets dropped) so it stays one page. Print from a local server (http://localhost:…/files/resume.html), not file://, or the monogram prints as a solid square.

## How the site is built
- Plain HTML/CSS. **All content is in `scripts/build.py`** (PROJECTS list + page functions). Edit there, then run `python3 scripts/build.py`. Never hand-edit the generated `.html` files.
- Case studies use the `"story"` format: a list of blocks (`split`, `images`, `beforeafter`, `system`, `phones`, `phonepanel`, `site`, `steps`, `video`, `reflection`). Images use `img(src, alt, fit, bg, ratio, cap)`; `cap` is the caption.
- `css/style.css` (colors, layout), `js/site.js` (phone menu), `scripts/share-card.html` (renders `images/share.jpg`).
- Preview: `python3 -m http.server 4200` in the folder, then http://localhost:4200. Headless Chrome caches, so use a fresh `--user-data-dir` for screenshots.
- Check before committing: broken links/images, no sideways scroll at 390px wide.

## Design system
- Colors: apricot `#FFEDD5` (bg), paper `#FFF6EA`, ink `#2B0616`, crimson `#470B24`, periwinkle `#B5BEDD`, periwinkle-deep `#4F5B9A`. Headers fade periwinkle → apricot.
- Fonts: Instrument Serif (headings), DM Sans (text). Monogram = crimson "AH" mark, no circle, no name text next to it in the nav.
- Follows her "Beautiful Type Checklist": curly apostrophes, single spaces, no tracking on mixed case, no widows/orphans, en-dashes in ranges.

## Projects (Home order)
Featured: **Intertwine** (final as of Nov 30, 2026; screenshots retaken with Mia & Ryan sample data). Then DreamCast, Droplet, Fruits of Passion, VOWS, Paws & Pastries, Splash Zone, Gator Graphix.
- **Fruits of Passion** added Dec 15, 2026 (AP1 Exhibits, Fall 2026; sources in `~/Desktop/Classes/AP1 Exhibits`). Co-curated with Ella Berard and Sarah McMahon. Since Dec 15 the page shows the whole team project: Amanda led the posters, social, email and wall text (didactic, pull quotes, labels); the logo, call for art and floor plan are credited to the team (takeaways and the website video were removed at her request; the website appears only as the prototype button, led by a teammate) ("Team" labels), never to her alone (don't credit her for it). Reflection drafted by Claude. Plus a Personal page (posters, sneakers, characters).
- **Droplet** added Oct 21, 2026 (after DreamCast). Still [check module] and [add design apps] in its facts; reflection drafted by Claude.
- **Hidden** (`"hidden": True` in build.py): **The Bench Film Festival** (archived Dec 15, 2026, at Amanda's request; its images stay in `images/bench`), **Music Box**. Waiting for her images and text.
- Verified facts: Bench fonts Social Gothic + Paralucent, Pantones 533/468/3546/4975/7544 C. VOWS fonts Elido (sans, wordmark/headlines) + Odile (serif), palette wine/butter/cream/gold/plum, 8 × 9.5 in. Paws fonts Decoy + Almarai. Intertwine fonts Elido (headings) + SF Pro (UI); both websites load Elido from Adobe Fonts; the app uses Alegreya Sans.

## Still open (ask her)
- Splash Zone: her specific role, Week 3, and "Next time" are still [brackets].
- Reflections on every case study were drafted from her notes; she may want to reword them.
- An unused dark VOWS cover scan: alternate cover or draft?
- 100-logo GIFs (13–15 MB) were left out; she could export them as MP4.
- Custom domain: amandahanssen.com was available (Porkbun suggested); she decided to wait.
- Job search: MVSB said to email mvsbmarketing@mvsb.com about summer 2027 (draft email was written in chat).
