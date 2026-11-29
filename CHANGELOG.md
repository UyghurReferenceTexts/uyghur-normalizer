# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versioning is [semantic](https://semver.org/), read for a data repository:

* **MAJOR** — text that normalized correctly under the previous release now
normalizes differently. A rule's target changed, a rule was withdrawn, the
pass order changed, or the CLI changed incompatibly.
* **MINOR** — new rules, new flags, new options. Text that was previously left
alone may now be corrected; text that was already corrected is unaffected.
* **PATCH** — documentation, tests, tooling. No change to any output.

Every entry that touches a map cites the source for the change. See the Sources
section of the README for the four reference works and their short numbers.

\---

## \[4.0.0] — 2026-11-29

MAJOR because existing rules now give different output: one calque target
changed, 17 calque rules gained the new `poss` flag, and four usage rules now
leave suffixed forms alone (see Changed).

All 37,455 rows of the 2009 word list [4] are now verified against the scans,
so the lexicon test checks all of [4] strictly.

### Added

- Rule flag **`poss`**: the replacement is a possessive compound that already
  ends in the 3rd-person possessive (`دۈيجاڭ`‎ → `ئەترەت باشلىقى`‎).
  A possessive on the variant is absorbed and case endings follow it
  (`دۈيجاڭى`‎ → `ئەترەت باشلىقى`‎, `دۈيجاڭغا`‎ → `ئەترەت باشلىقىغا`‎);
  a plural or derivational suffix, which would have to go inside the compound,
  is declined and reported. Previously `جۈنجاڭى`‎ gave
  `كورپۇس كوماندىرىسى`‎ and `دۈيجاڭلار`‎ `ئەترەت باشلىقىلار`‎.
- `normalizer/calque_map.tsv` — 29 rules (107 to 136), from the audited 2009
  word list [4] and from [1] and [2], each with its evidence row in a comment.
  Ranks (`داجياڭ`‎ → `چوڭ گېنېرال`‎, `شاۋشياۋ`‎ → `مايور`‎,
  `يۈەنشۇەي`‎ → `مارشال`‎, `دۈيجاڭ`‎ → `ئەترەت باشلىقى`‎), food and
  household (`دادۇر`‎ → `سويا پۇرچاق`‎, `سولياۋ`‎ → `پىلاستىكا`‎,
  `گۇەنسەي`‎ → `تاۋۇت`‎), trades (`سەيپۇڭ`‎ → `ماشىنىچى`‎,
  `سەنپەن`‎ → `چوت`‎) and `خۇيزۇ`‎ → `تۇڭگان`‎. Spelling variants
  found in the dictionaries are covered side by side (`كەيگۇەن`‎ /
  `كەيگۈەن`‎, `دايۇەنشۇەي`‎ / `دايۈەنشۇەي`‎, `سىلىڭيۇەن`‎ /
  `سىلىڭيۈەن`‎). Derived forms that the suffix engine would garble get
  their own rule (`سەيپۇڭچىلىق`‎ → `ماشىنىچىلىق`‎, not
  `ماشىنىچىچىلىق`‎; `دادۇر-پۇرچاق`‎ → `سويا پۇرچاق`‎).
- `normalizer/usage_map.tsv` — 179 rules (545 to 724).
  - A second source: a list of common misspellings circulated online as
    images, each written "(X ئەمەس) Y", transcribed and checked by hand
    (`tools/usage_web_pairs.tsv`, 198 pairs). 181 pass the same filters as the
    [2] pairs (`جەميەت`‎ → `جەمئىيەت`‎, `رايۇن`‎ → `رايون`‎,
    `بولىدو`‎ → `بولىدۇ`‎). The list gives many inflected forms, so a
    target counts as attested when its stem is a headword of [4] or [1]. Left
    out: 6 whose wrong form is a real word (`ئازغىنا`‎, `چىراق`‎), 5 the
    imla maps already fix, 1 too short, and 5 held with no attestation.
  - Two [2] pairs, `ئۆيچىلىك`‎ and `دۆمبەل`‎: the audit corrected the
    headwords that had kept them out.
  - `normalizer/usage_map_origin.tsv` now names the source of each rule
    (`[2] D90-…`‎ or `web web-NNN`‎).

### Changed

- `normalizer/calque_map.tsv`: `جىيەندۈي`‎ → `دېڭىز فىلوتى`‎ changed to
  → `ئېسكادرا`‎, per [4] D_33822 (`ئېسكادرا = جيەندۈي`‎); the spelling
  printed in [4], `جيەندۈي`‎, is added alongside. **This changes output.**
- `normalizer/calque_map.tsv`: 17 rules whose replacement is a possessive
  compound now carry `poss` (`گوۋۇيۈەن`‎, `گۇڭئەنجۈ`‎, `پەيچۇسو`‎,
  `تۇەنجاڭ`‎, `جۈنجاڭ`‎, `سىلىڭبۇ`‎, `دۇفۇ`‎, `مەنچىڭ`‎ and
  others). **This changes output** for suffixed forms.
- `normalizer/usage_map.tsv`: `سېلىنچى`‎, `قۇرئى`‎, `كاسكى`‎ and
  `سەكە`‎ now carry `nosfx`. The first three are the correct forms raised
  before a suffix (`لىم سېلىنچىسى`‎ is right); `سەكە`‎ began a real
  word (`سەكەنتىر`‎). Both were caught by the lexicon test once [4] was
  fully verified. `tools/build_usage_map.py` now sets `nosfx` for the raised
  case automatically, and also when the wrong form begins a word inside a
  multi-word headword (`چۇكا`‎ in `چاكار-چۇكار`‎).
- `tests/data/lexicon_snapshot.tsv.gz` rebuilt: 91,741 verified forms
  (was 49,614). `normalizer/provenance.tsv` regenerated.
- `tests/test_suffix.py`: cases for `poss`. README: the flag is documented
  under Rule flags.
- CI: tested on Python 3.10 and 3.12; Python 3.9 (end of life October 2025)
  is no longer tested, and the README now says 3.10+.

## \[3.0.0] — 2026-10-23

MAJOR because rule targets changed (see Fixed): text those rules rewrote under
the previous release now comes out differently.

### Added

- `normalizer/calque_map.tsv` — 22 rules (85 to 107), from [4], [1] and [2],
  reviewed against the scans; the evidence row of each is in a comment above it.
  Military ranks and units (`جياڭلىڭ`‎ → `ھەربىي قوماندان`‎,
  `جۈنتۈەن`‎ → `كورپۇس`‎; [4] and [1] print the latter as
  `جۈنتۇەن`‎, so both forms are covered), food (`دۇفۇ`‎ →
  `پۇرچاق ئۇيۇتمىسى`‎, `تاتلىقياڭيۇ`‎ → `تاتلىق بەرەڭگى`‎) and
  `پىڭفاڭ`‎ → `كىۋادرات`‎.
- Korea. `چاۋشيەن`‎, the name the PRC country tables use for North Korea,
  becomes `شىمالىي كورېيە`‎; Korea in general becomes `كورېيە`‎:
  `چاۋشيەن يېرىم ئارىلى`‎, `چاۋشيەن تىلى`‎, `چاۋشيەنچە`‎,
  `چاۋشيەن يېزىقى`‎, `چاۋشيەن مىللىتى`‎, `چاۋشيەن ئۇرۇشى`‎,
  `چاۋشيەنشۇناس`‎ and two plant names. `چاۋشيەنچى`‎ covers the raised
  stem (`چاۋشيەنچىدە`‎ → `كورېيەچىدە`‎), and `چاۋشيەنزۇ`‎ (朝鲜族) becomes
  `كورېيەلىك`‎.
- `بەنگۇڭتىڭ`‎ (办公厅) → `باش ئىشخانا`‎, as against 办公室 = `ئىشخانا`‎;
  flagged `raise`, so `بەنگۇڭتىڭى`‎ → `باش ئىشخانىسى`‎.

### Fixed

- `normalizer/calque_map.tsv`: targets that were transcription errors.
  **These change output.**
  - `چىڭسەي`‎ → `يېشىللۈك`‎ corrected to → `يېشىلكۆك`‎ ([4] D_13425).
  - `لېيتېنانت`‎ corrected to `لېيتېنات`‎, as printed in [2]
    D90-4-10128 and [1] D01-11860, in `جۇڭۋېي`‎ → `لېيتېنات`‎,
    `شاۋۋېي`‎ → `كىچىك لېيتېنات`‎ and `جۇڭجياڭ`‎ →
    `گېنېرال لېيتېنات`‎ (previously hyphenated).

### Changed

- `tests/data/lexicon_snapshot.tsv.gz` rebuilt from the current headword
  lists: 49,614 verified forms (was 36,433).
- `normalizer/provenance.tsv` regenerated.

## \[2.1.0] — 2026-10-18

### Added

\- `normalizer/calque\\\_map.tsv` — 34 rules (51 to 85), from cross-references and

&#x20; \[خەن] entries in \[4], \[1] and \[2], reviewed against the scans; the evidence

&#x20; row of each is given in a comment above it. Military ranks and organs

&#x20; (`سىلىڭبۇ`‎ → `قوماندانلىق شىتابى`‎, `شاڭشياۋ`‎ → `پولكوۋنىك`‎), food and plants

&#x20; (`بەسەي`‎ → `يېسسىۋېلەك`‎, `ياڭيۇ`‎ → `بەرەڭگى`‎), and a few historical terms.

&#x20; `موما`‎ was left out: it also means \*grandmother\*.

&#x20; Among them `ساۋمېي`‎ → `بۆلجۈرگەن`‎ (strawberry, 草莓) and `شاڭجاۋ`‎ →

&#x20; `بانان`‎ (banana, 香蕉): Mandarin loans for fruits that have long-established

&#x20; Uyghur names. Both appear in the fruit list of a primary-school Uyghur

&#x20; textbook, next to native names such as `گىلاس`‎ and `قوغۇن`‎, as shown in a

&#x20; Douyin video (seen September 2026; the edition could not be identified).

\---

## \[2.0.1] — 2026-10-17

Documentation only. No change to any output.

### Changed

* README: link to the companion dataset uyghur-headword-lists (GitHub and
Hugging Face).
* LICENSE and README: the license split now covers `tools/` (MIT for scripts,
CC BY 4.0 for data) and `tests/data/` (CC BY 4.0); fixed the script name.
* CITATION.cff: abstract wording.

\---

## \[2.0.0] — 2026-10-17

Rules checked against the audited headword lists of \[4] and \[1]. Only rows
verified by hand against the scan were used as evidence; row ids and scan
images are given so each decision can be re-checked.

MAJOR because rules were withdrawn and one target changed (see Changed and
Removed): text those rules rewrote under the previous release is now left as
written or comes out differently.

### Added

* Opt-in **usage pass** (pass 0, `--usage`; override with `--usage-map`):
common misuses to their correct form, e.g. `ئاپارات`‎ → `ئاپپارات`‎.
Off by default: it corrects word choice rather than spelling, and would also
change regional or literary forms used on purpose. It runs before the calque
pass, so a pre-2009 spelling in a replacement is corrected by the era and
loan passes (`گىراپا`‎ → `گرافىك`‎ → `گىرافىك`‎).
* `normalizer/usage\\\_map.tsv` — 543 rules from the 685 توغرىسى entries of \[2],
built by `tools/build\\\_usage\\\_map.py`. A pair is left out when its wrong form
is a headword of \[4] or \[1] or a word inside one (100, e.g. `ئال`‎ "take",
`گۈندە`‎ in `ئارا گۈندە`‎), when it has three letters or fewer (14), or
when its correct form is not attested in \[4] or \[1] even after normalization
(27, held for review). 54 rules carry `nosfx` because the wrong form begins
a real word. Every rule's correct form is attested in a row of \[4] or \[1]
checked against the scan. `normalizer/usage\\\_map\\\_origin.tsv` records the \[2]
row of each; `tools/usage\\\_target\\\_overrides.tsv` replaces \[2]'s form where it
is correct but pre-2009 (`چىڭگىلىماچ`‎ → `جىڭگىلىماچ`‎, \[1] D01-12151).
* `tests/test\\\_lexicon.py` also runs the usage pass over every verified
headword; `tests/test\\\_maps.py` applies the map invariants to it.
* `normalizer/provenance.tsv` gains an `origin` column (\[2] row for usage rules);
for passes 0–1 the evidence is looked up for the replacement as passes 2–3
leave it.
* README: Pass 0 section; the lexicon test and the rebuild commands under Tests.
* `tests/test\\\_lexicon.py` — the orthographic passes must leave every verified
headword and sub-entry of \[4] and \[1] unchanged. Hits on unverified rows are
reported, not failed: the extraction model was trained on web Uyghur and may
have written a web form the book does not print. The calque pass is not
tested this way, since it replaces attested words by editorial choice.
* `tests/data/lexicon\\\_snapshot.tsv.gz` — 125,256 written forms from \[4] and
\[1], 35,852 of them verified, built by `tools/build\\\_lexicon\\\_snapshot.py`.
* `tests/data/lexicon\\\_exceptions.tsv` — forms printed against an imla rule,
each with a verified row and its scan: `تەكىيىسىمان`‎, `تەكىيىلىك`‎,
`كاربيۇراتور`‎.
* `tools/lexicon\\\_review.py` — writes the review queue behind the lexicon test.
* `normalizer/imla\\\_loan\\\_map.tsv`: `گرېتسىيە`‎ → `گىرېتسىيە`‎
(Greece). Only `گرېتسىيەدىكى`‎ and `گىرىتسىيە`‎ were covered, so the
bare and most suffixed forms were left alone. Target per the 2011 country
table, checked against the scan.

### Changed

* `normalizer/imla\\\_loan\\\_map.tsv`: `سلوۋاكيە`‎ → `سلوۋاكىيە`‎ corrected
to `سلوۋاكيە`‎ → `سىلوۋاكىيە`‎ (Slovakia). **This changes output.**
The replacement kept the initial cluster that §IX.2 of \[4] breaks up; compare
`سلوۋاك`‎ → `سىلوۋاك`‎ in the same map. Target per the 2011 country
table, checked against the scan.

### Removed

* `normalizer/imla\\\_loan\\\_map.tsv` — 871 rules to 867. **Each of these changes
output**: text the rules used to rewrite is now left as written.

  * `رادىئۇ`‎ → `رادىيو`‎. No dictionary uses `رادىئۇ`‎ for *radio*;
every word that begins with it is *radius*, `رادىئۇس`‎ (\[4] D\_15644,
verified). As a stem rule it turned `رادىئۇس`‎ into `رادىيوس`‎.
  * `رادىيۇ`‎ → `رادىيو`‎, for the same reason. `رادىيۇ`‎ is never
*radio* in the dictionaries, and the rule turned `رادىيۇس`‎ (a variant
spelling of *radius*) into `رادىيوس`‎.
  * `ئاستانە`‎ → `ئاستانا`‎. `ئاستانە`‎ is an ordinary word (\[4]
D\_00891, \[1] D01-21640, both verified). A Kingston-class collision with the
capital `ئاستانا`‎.
  * `نىئوبىي`‎ → `نىيوبىي`‎ and `پاترىئارخال`‎ → `پاترىيارخال`‎.
\[1] prints the `ئ`‎ forms (D02-10355, D01-05516, D01-05517, checked
against the scans); \[4] lists neither word.

### Upgrading

No change to the command line or the map format. Text processed with the
default passes changes only where a rule under Changed or Removed applies.
The usage pass is off unless you add `--usage`.

## \[1.1.0] — 2026-08-19

### Added

* Two map invariants, enforced in CI:

  * a replacement may not begin with its own variant unless the rule carries
  `nosfx`;
  * a variant may not start with a character that cannot begin a Uyghur word.
* `check\\\_new\\\_rules.py` reports the same two conditions as `PREFIX` and
`UNFIREABLE`.

### Changed

* The `لۇشيەن`‎ → `مۇساپە`‎ rule in `normalizer/calque\\\_map.tsv` now
carries the `raise` flag. **This changes output.** `مۇساپە`‎ is an ordinary
`ە`‎-final noun, so its final vowel raises before a suffix. Suffixed
forms now normalize to `مۇساپىسى`‎ and `مۇساپىدە`‎, where 1.0.x
produced `مۇساپەسى`‎ and `مۇساپەدە`‎. The 1.0.x forms were wrong.
* The declined-matches report no longer tells you to add a map entry for
`nosfx` skips, which are working as intended.

### Fixed

* `normalizer/imla\\\_loan\\\_map.tsv` — 873 rules to 871.

  * Vienna: `ۋىيېنا`‎ → `ۋيېننا`‎ corrected to `ۋىيېنا`‎ →
`ۋىيېننا`‎. **This changes output.** The replacement had lost its
`ى`‎, which made it the only rule in the map running against the
epenthesis direction of §IX.2 — compare `ۋيېتنام`‎ →
`ۋىيېتنام`‎, which inserts the same vowel. Checked against the source
image: the post-2009 form is `ۋىيېننا`‎, the pre-2009 form
`ۋىيېنا`‎. A transcription error, not a rule.
  * Kingstown-class defect: `لۇئاند`‎ → `لۇئاندا`‎ and
`مالابو`‎ → `مالابوئا`‎ now carry `nosfx`. In both, the variant is
a prefix of its own replacement, so every already-correct occurrence looked
like the variant plus a suffix. The suffix engine declined rather than
corrupting them, which is how they were found.
  * Removed `مىچىسى`‎ → `مچىسى`‎ and `ڭىنىڭ`‎ → `ڭنىڭ`‎.
Neither variant is a word; both are extraction fragments. The second could
never fire, as no Uyghur word begins with `ڭ`‎.

### Upgrading

Output changes for suffixed `لۇشيەن`‎ and for `ۋىيېنا`‎. If you
normalized a corpus with 1.0.0 or 1.0.1, re-run it.

## \[1.0.0] — 2026-08-18

First public release.

### Added

* `uyghur\\\_normalizer.py` — three ordered passes (calque → era → imla\_loan) with
an opt-in fourth pass for model-specific fixes (`--fix-map`).
* Suffix re-derivation against the replacement: vowel harmony, voicing
assimilation, vowel-final versus consonant-final, and raising between
suffixes. Where the derivation is not safe the tool declines and reports
rather than guessing.
* Rule flags `nosfx` and `raise` (optional third TSV column).
* Per-pass switches `--no-calque`, `--no-era`, `--no-loan`.
* `check\\\_new\\\_rules.py` — vets a batch of proposed rules against the existing
maps and against itself before anything is appended.
* `normalizer/calque\\\_map.tsv` — 51 rules.
* `normalizer/era\\\_map.tsv` — 1,245 rules. Pre-2009 `ىيى` forms to the 2009
`ىيە` standard. 163 confirmed directly against \[4], 1,082 by class rule,
5 exceptions recorded where \[4] mapped toward `ى`.
* `normalizer/imla\\\_loan\\\_map.tsv` — 873 rules. Loanword shape per the rule prose
  of \[4] §V.3 (hiatus) and §IX.2.1–4 (initial clusters), arbitrated word by word
  against \[1] and \[2]. The example word lists inside the rule prose carry
  transcription noise and were not used as evidence.

  * 769 rules in the initial build.
  * 95 country, capital and language names added 2026-08-17, aligned from \[3]
  against \[4].
  * 9 loanword forms added 2026-08-18.
* `tests/test\\\_suffix.py`, `tests/test\\\_maps.py` — 46 tests. Map invariants and
pipeline idempotence run in CI on every push.

### Not included

* `كىڭستون → كىڭستوۋن` (Kingstown) was dropped from the 2026-08-17 batch. The
2009 spelling of Kingston is identical to the 2006 spelling of Kingstown, so
the rule would corrupt every correctly-spelled Kingston. `كىنگستون → كىڭستون`
is kept. Caught by the idempotence test.
* Terminology preferences among forms that are all attested. The Cold War is
written at least three ways in published Uyghur, and choosing between them is
an editorial act, not a correction.

