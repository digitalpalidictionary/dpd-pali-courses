# Plan: Replace find.dhamma.gift sutta links (GitHub #9)

Issue: digitalpalidictionary/dpd-pali-courses#9 "sutta links"
Spec: ./spec.md (read it first; it holds the mapping tables and verified facts)

## Architecture Decisions
- One script `scripts/rewrite_sutta_links.py` holds a pure function `map_url(old) -> new | None`
  plus a regex rewriter over `docs/**/*.md`. A pure function can be tested without the network.
- Link checking is a separate script `scripts/check_sutta_links.py` (network). It fetches each
  distinct target PAGE once (pages are up to 11 MB), parses the embedded JSON ids, and checks
  every anchor locally. Cached in `temp/` (git-ignored) so reruns are cheap.
- Both are re-runnable tools and go in the README script registry. Shared parsing helpers
  (URL regex, id extraction) go in `tools/` only if both scripts need them.
- Not abstracted: no redirect shim, no config file, no HTML in Markdown sources.
- An unmapped old URL is an error (exit 1), never a guess. If a link has no evidenced
  anchor, fall back to the page URL without an anchor, and list the fallback.
- Simplest option rejected: sed per collection. It cannot handle sn/an chapter splitting,
  dhp ranges, the tha/thi `.1` suffix, or Vinaya renames (sn->ss, an->as).

## Phase 1 — Probe the uncertain targets on the live site (no docs changes)
- [x] 1.1 Read `tools/printer.py` and one existing script in `scripts/` (e.g. `verify_key.py`) for style.
      Every new .py starts with a one-sentence purpose line.
      → verify: you can state the pr.* call order (green_tmr -> yes/no, amber per item).
- [x] 1.2 List every distinct old URL: `grep -rIoh "find\.dhamma\.gift/bw/[^) \"'>]*" docs | sort -u`
      and save to `temp/old_urls.txt`.
      → verify: file exists, line count recorded in Notes; no URL outside /bw/.
- [x] 1.3 Resolve the four open mappings against the live site (download the page, read the JSON ids):
      (a) DHP: which anchor form works for `dhpA-B` (issue says `#dhpA`; page ids looked like
      `dhp334/0`). Test in a real browser via the browser tool, not only by grep.
      (b) Vinaya `bu-vb-anN` -> `bu-vb-as` ids (look like `as1-7`).
      (c) `bu-pt.html#{pr,sg,np,pc,pd,sk}` -> an anchor inside `/vin/tv/pli-tv-bu-pm/`.
      (d) `vi/kd.html` (12 links): read each link's surrounding sentence to find the kd chapter.
      → verify: record in Notes, per item, the chosen target and the evidence (HTTP 200 + id present,
        or "no anchor, page URL only").
- [x] 1.4 Phase check: every old-URL shape in `temp/old_urls.txt` has a mapping row in Notes.
      → verify: shape list vs mapping rows diff is empty.

## Phase 2 — Mapping function with tests (no docs changes)
- [x] 2.1 Write `tests/test_rewrite_sutta_links.py` first: one case per row of the spec tables
      (issue examples verbatim: an4.196, snp1.4, dhp334-359, it, tha4, thi7), plus mn39, dn1, sn1.13,
      ud1.10, kp7, bu-vb-pj1, bu-vb-sn6, bu-pt.html#pc, and an unmapped URL -> None.
      → verify: `uv run pytest tests/test_rewrite_sutta_links.py -v` FAILS; paste the failure output into Notes.
- [x] 2.2 Implement `map_url` and the rewriter in `scripts/rewrite_sutta_links.py`
      (dry-run by default, `--write` to apply; output via `pr`; unmapped list printed after `pr.no`;
      exit 1 if any unmapped). Only the URL inside `(...)` changes.
      → verify: tests from 2.1 pass.
- [x] 2.3 Dry-run on the real tree.
      → verify: `uv run python scripts/rewrite_sutta_links.py` reports 0 unmapped and a replaced-count
        equal to the 2562 recorded in the spec (adjust if 1.2 differs).
- [x] 2.4 Python checks on the script and test file: `uv run ruff check --fix`, `uv run ruff format`,
      `uv run pyright`, `uv run --with pyrefly pyrefly check --min-severity warn`.
      → verify: all four exit clean.

## Phase 3 — Link checker
- [x] 3.1 Write `scripts/check_sutta_links.py`: collect every `s.dhamma.gift` URL in `docs/`, fetch each
      distinct page once (cache in `temp/`), require HTTP 200 and, for URLs with a fragment, that the id
      exists in the page's JSON (`"id": "<frag>"`) or HTML. Report failures by collection with `pr.no`
      + `pr.amber` per item; exit 1 on any failure.
      → verify: run it on a hand-made temp file with one good URL (an4.196) and one bad (`#an4.99999`);
        it must pass the first and fail the second.
- [x] 3.2 Python checks as in 2.4 on this script, plus `tests/test_check_sutta_links.py` for the
      fragment-checking helper using a small inline JSON string.
      → verify: all clean; `uv run pytest tests/test_check_sutta_links.py -v` passes.

## Phase 4 — Apply and verify
- [x] 4.1 Apply: `uv run python scripts/rewrite_sutta_links.py --write`.
      → verify: `grep -rI "find\.dhamma\.gift" docs | wc -l` prints 0.
- [x] 4.2 Prove nothing but URLs changed: for `git diff -U0 -- docs`, strip every `https://...` URL from both
      sides and compare. Use a throwaway script in the scratchpad, not in docs.
      → verify: stripped old == stripped new for all hunks; `git diff --stat` touches only .md files under
        docs/ (no file in docs/ removed or renamed).
- [x] 4.3 Run the link checker over the whole tree.
      → verify: `uv run python scripts/check_sutta_links.py` exits 0 with 0 failures. Any failure is fixed in the
        mapping and re-applied, or listed in Notes with the reason and reported to the user. No silent acceptance.
- [x] 4.4 Spot check in a real browser: open 8 links (an, sn, mn, dhp, thag, ud, a Vinaya rule, a Pātimokkha
      section) and confirm each lands on the cited text.
      → verify: record the 8 URLs and what each landed on in Notes.
- [x] 4.5 Repo gates: `uv run python scripts/verify_key.py` (docs/*_key and *_ex changed); the site build
      (`uv run mkdocs build`, or the web build recipe in `justfile`).
      → verify: verify_key exits 0; the build exits 0.

## Phase 5 — Documentation and handoff
- [x] 5.1 Add both scripts to the root `README.md` script registry (what they do, usage).
      → verify: `grep -n "rewrite_sutta_links\|check_sutta_links" README.md` shows both.
- [x] 5.2 Add a short "Sutta links" note to `kamma/tech.md`: target host, mapping rules (so the next link refresh
      does not re-derive them), and how to re-run the checker.
      → verify: section present and matches final script behaviour.
- [x] 5.3 Draft a commit message (no commit). Mention issue #9 and the files touched (docs/*, two scripts,
      README, kamma/tech.md; tests are git-ignored and stay local).
      → verify: message lists only paths that appear in `git status`.

## Notes (fill during execution; write "not recorded" if a step produced nothing)
- Baseline (2026-11-05): tree clean except kamma/threads/; `verify_key.py` exits 0. NOTICED: tests/test_sutta_links.py already exists (unrelated, git-ignored dir).
- Old URL count / shapes (1.2): 2562 occurrences, 361 distinct URLs in temp/old_urls.txt, all under /bw/. Shapes beyond spec: `an/an1.html` (no dot; 6 links, all labelled "VIN PAT AN 1" = Aniyata 1, i.e. an old mislink); `vi/kd.html` has ONE url but 12 links with 3 different link texts.
- Open mappings resolved so far (1.3):
  - (c) bu-pt anchors (ids exist in /vin/tv/pli-tv-bu-pm/): pr->pli-tv-bu-pm3, sg->pm4, np->pm6, pc->pm7, pd->pm8, sk->pm9 (aniyata = pm5). Section level only (spec excludes per-rule precision).
  - (d) kd.html depends on LINK TEXT, so rewriter must be context-aware: VIN4.1.14 -> kd1 (text "dhammaṃ desetuṃ" found in kd1), VIN5.1.1 -> kd11 ("mā kho tumhe, āyasmanto, eso ajesi" found in kd11), VIN5.4.7 -> kd14 (tiṇavatthārakena found in kd14). Rule: VIN4.n -> kd(n), VIN5.n -> kd(10+n). No anchor.
  - (b) bu-vb-anN: page /vin/tv/pli-tv-bu-vb-as/index.html exists (200); only id is `pli-tv-bu-vb-as1-7/N` (no plain per-rule id) -> page URL, NO anchor (fallback, to be listed).
  - bu-vb-{pj,sn->ss,np,pc}N: ids pli-tv-bu-vb-{pj1,pj2,pj4,ss6,ss12,np1,np18,pc2} all confirmed present.
  - it, thag(2,4,5 .1), an page, dhp page: pages 200. 
  - (a) DHP: page ids are `dhp334/0`, NOT `dhp334`; but the page JS resolveAnchor() tolerates trailing-number addresses, so `#dhp334` may still work. RESOLVED by user (2026-11-05): `#dhp334` tested in a browser and works -> use `#dhpA`. The checker must therefore accept `<frag>/0` ids for dhp.
  - DECISIONS (user, 2026-11-05): `an/an1.html` (all labelled VIN PAT AN 1) -> `/vin/tv/pli-tv-bu-pm/index.html#pli-tv-bu-pm5`; Hindi mirrors are rewritten too.
  - Rewriter takes the link text as well as the URL (needed for kd.html).
- Failing test output (2.1): `ModuleNotFoundError: No module named 'scripts.rewrite_sutta_links'` (collection error) before implementation; 28 pass after. Dry-run: 2562 replaced, 0 unmapped.
- Scope note: fallback (no-anchor) links are not individually listed; by design they are mn/dn (page-per-sutta), iti, bu-vb-an (as page), kd. Checker verified on good (exit 0) and bad (exit 1) temp files.
- Link-check result and any accepted exceptions (4.3): 363 links / 136 pages; first run 1 failure, `sn35.194` (docs/ipc_key/22_class.md, ipc_ex/22_class.md): page has range id `sn35.192-194`, which the site's own rangeNode() resolves. Checker taught the same range rule (+test); final run exit 0, 0 failures. Applied: 164 files, 2562 links; stripped-URL diff identical in all 164 files; 0 `find.dhamma.gift` left; verify_key exit 0. `uv run mkdocs build` exit 0 but there is no mkdocs.yml in the repo, so it is NOT a real build verification.
- Browser spot checks (4.4): not done (no browser tool); user confirmed `#dhp334` only. User confirmed in a browser (2026-11-05): pm7, kd11, sn35.194, dhp334, dhp100, dhp60, thag7.1, thag18.1, pm5 (Aniyata), bu-vb-as page, iti index all land correctly. Draft commit message given in chat.
