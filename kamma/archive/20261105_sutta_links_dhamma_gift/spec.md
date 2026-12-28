# Spec: Replace dead find.dhamma.gift sutta links with s.dhamma.gift

## GitHub issue
digitalpalidictionary/dpd-pali-courses#9 "sutta links" (open, no comments)

## Overview
All sutta references in the course Markdown link to `https://find.dhamma.gift/bw/...`,
which is no longer public. Rewrite them to the equivalent `https://s.dhamma.gift/...` URLs,
including the Vinaya links, and prove that every new link works.

## Current state (verified 2026-11-05 by grep + curl)
- 2562 occurrences of `find.dhamma.gift`, ALL inside `docs/`, in ~190 `.md` files.
  Nothing in scripts/, tools/, identity/, README, workflows.
- Folders: bpc, bpc_ex, bpc_key, ipc, ipc_ex, ipc_key, plus the unpublished Hindi
  mirrors bpc_hi, bpc_hi_ex, bpc_hi_key.
- Form is always an inline Markdown link: `([MN39](https://find.dhamma.gift/bw/mn/mn39.html))`.
- Counts by collection: mn 647, sn 549, an 457, vi (Vinaya) 248, dn 195, snp 175,
  dhp 138, tha 65, ud 58, kp 14, it 14, thi 2.
- Old URL shapes (digits normalised): mnN.html, snN.N.html, anN.N.html, dnN.html,
  snpN.N.html, udN.N.html, kpN.html, dhpA-B.html, it.html, thaN.html, thiN.html,
  vi/bu-pt.html#{pc,sg,np,pr,sk,pd}, vi/kd.html, vi/bu-vb-{pj,sn,pc,np,an}N.html.
- The new site renders its pages from JSON embedded in the HTML, so anchors are
  `"id": "<fragment>"` entries in the page data, not plain `id="..."` attributes.

## Target mapping
Given in the issue (copy as-is):

| old | new |
|---|---|
| an/anX.Y.html | /an/anX/index.html#anX.Y |
| snp/snpX.Y.html | /kn/snp/index.html#snpX.Y |
| dhp/dhpA-B.html | /kn/dhp/index.html#dhpA |
| it/it.html | /kn/iti/index.html |
| tha/thaN.html | /kn/thag/index.html#thagN.1 |
| thi/thiN.html | /kn/thig/index.html#thigN.1 |

Not in the issue, proposed from probing the live site:

| old | new | evidence |
|---|---|---|
| mn/mnN.html | /mn/mnN/index.html | mn1, mn39 return 200; one page per sutta |
| dn/dnN.html | /dn/dnN/index.html | dn1 returns 200 |
| sn/snX.Y.html | /sn/snX/index.html#snX.Y | same layout as AN; ids sn1.1, 1.13, 1.28, 1.30 found |
| ud/udX.Y.html | /kn/ud/index.html#udX.Y | ids ud1.10, ud5.5 found |
| kp/kpN.html | /kn/kp/index.html#kpN | ids kp5, kp7, kp9 found |

Vinaya (248 links), found on the live site:
- Book pages return 200: `/vin/tv/pli-tv-bu-vb-{pj,ss,np,pc,pd,sk,as,ay}/index.html`,
  `/vin/tv/pli-tv-bu-pm/index.html`, `/vin/tv/pli-tv-kd1..kd22/index.html`.
- Per-rule ids exist inside them: `pli-tv-bu-vb-pj1`, `pc1`, `np1`, `ss1`, `pd1`, `sk1`.

| old | new | status |
|---|---|---|
| vi/bu-vb-pjN.html | /vin/tv/pli-tv-bu-vb-pj/index.html#pli-tv-bu-vb-pjN | pj1 confirmed |
| vi/bu-vb-{pc,np}N.html | same pattern with pc / np | page and id style confirmed; each N used still to check |
| vi/bu-vb-snN.html | /vin/tv/pli-tv-bu-vb-ss/index.html#pli-tv-bu-vb-ssN | old `sn` = new `ss`; ids to check |
| vi/bu-vb-anN.html | /vin/tv/pli-tv-bu-vb-as/index.html#... | new ids look like `as1-7`: uncertain |
| vi/bu-pt.html#{pr,sg,np,pc,pd,sk} | /vin/tv/pli-tv-bu-pm/index.html + section anchor | pm ids are numeric (`pm3.1`...): anchor per section must be looked up |
| vi/kd.html | /vin/tv/pli-tv-kd?/index.html | 12 links; old URL names no chapter, derive from the surrounding sentence |

## Decisions (user, 2026-11-05)
- `an/an1.html` (6 links, all labelled "VIN PAT AN 1" = Aniyata 1; old URL was a mislink) -> `/vin/tv/pli-tv-bu-pm/index.html#pli-tv-bu-pm5`.
- `#dhpA` works in a browser (user-tested); page ids are `dhpA/0`, so the checker accepts `<frag>/0`.
- Hindi mirrors rewritten too.
- Pātimokkha sections: pr=pm3, sg=pm4, np=pm6, pc=pm7, pd=pm8, sk=pm9. `vi/kd.html` is resolved from link text `VIN4.n` -> kd(n), `VIN5.n` -> kd(10+n). `bu-vb-anN` -> `/vin/tv/pli-tv-bu-vb-as/index.html` without anchor (fallback).

## What it should do
1. A script rewrites every `find.dhamma.gift/bw/...` URL in `docs/` to the mapped
   `s.dhamma.gift` URL (link target only; link text and all other content untouched).
2. Fail loud: any old URL that matches no mapping is reported and makes the script
   exit 1. It is never guessed. Where no anchor is evidenced, the page URL without an
   anchor is used and listed as a fallback.
3. After the rewrite, zero `find.dhamma.gift` strings remain in `docs/`.
4. A separate link checker verifies every new URL against the live site: HTTP 200 and,
   for anchored links, the id exists in the page data.

## Assumptions & uncertainties
- Hindi mirrors (bpc_hi*) are rewritten too: they are copies of the English files, and
  leaving dead links there would be inherited at publication. (Assumption.)
- Verified: ids for sn, ud, kp, snp, thag, thig and Vinaya `pj1`; page existence for
  mn, dn, an and all Vinaya book pages.
- NOT verified: `#dhpA` (page ids looked like `dhp334/0`; the issue says `#dhp334`
  works, needs a real-browser check), `#anX.Y` in AN pages (issue-given), the Vinaya
  `as` ids, the Pātimokkha section anchors, the kd chapter of each `kd.html` link.
- `it.html` has no verse number in the old URL, so all 14 ITI links land on the ITI
  index page.
- `tha4.html` -> `#thag4.1` points at the first poem of that chapter only (follows the
  issue's example); same for thi.
- Whether `scripts/clean_dead_links.py` touches these hosts: read, it only handles
  local `.md` links, so it is unrelated.
- The new site's pages are large (up to ~11 MB for AN4). The checker fetches each page
  once and checks all its ids locally.

## Constraints
- docs/ data preservation: change URL text only. Stripping all URLs from the diff must
  leave identical text on both sides.
- Clean Markdown: no HTML, no redirects or shims in the sources; plain Markdown links only.
- New scripts start with a one-sentence purpose line, use `tools/printer.py` (`pr`) for
  output and icecream for debug, are added to the root README script registry, and pass
  ruff / pyright / pyrefly. Tests go in `tests/` (git-ignored locally).
- `uv run python scripts/verify_key.py` must exit 0, because docs/*_key and docs/*_ex change.
- Do not commit; draft a commit message only.

## How we'll know it's done
- `grep -r "find.dhamma.gift" docs` returns nothing.
- Stripping all URLs from `git diff` hunks leaves identical text on both sides; no file
  in docs/ is removed or renamed.
- `scripts/check_sutta_links.py` exits 0: every new URL returns 200 and every anchored id
  exists. Any failure is fixed, or listed with the reason and reported to the user.
- A real-browser spot check of 8 links (one per collection group) lands on the cited text.
- `verify_key.py` exits 0; the site build succeeds.
- `kamma/tech.md` records the target host, the mapping rules and how to re-run the checker.

## What's not included
- Changing link text, or adding verse-level precision the old URLs never had.
- Replacing the `s.dhamma.gift` links with SuttaCentral or any other source.
- Publishing the Hindi course.
