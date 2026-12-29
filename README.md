# PaperRush

Every paper. One tap.


Official-source link directory for CA and CMA with a private device reader. Build with Node 24 using `npm ci --omit=optional --ignore-scripts && npm run build`. Serve only the generated dist folder with `python -m http.server 8000 -d dist`. The deployment installs pinned Mozilla PDF.js from npm. Its worker, font, CMap and WASM assets are self-hosted.

## Catalogue snapshot · 29 December 2026

[CA Foundation](https://www.icai.org/post/foundation-nset), [Intermediate](https://www.icai.org/post/19156) and [Final](https://www.icai.org/post/final-nset) list 4, 6 and 6 papers respectively. [CMA Syllabus 2022](https://cdn.icmai.in/upload/students/Syllabus2022/Curriculum_2022.pdf#page=1) lists 4, 8 and 10 choices respectively. Paper 20 is a choice of one elective.

Selected recent and announced terms use [ICAI announcements](https://www.icai.org/category/examination-students/1), [January 2027](https://www.icai.org/post/24478), [May 2027](https://resource.cdn.icai.org/95537exam-may27announ.pdf), [ICMAI December 2026](https://cdn.icmai.in/upload/about/JournalTopic/24_20261116084109.pdf) and [earlier CMA terms](https://www.icmai.in/ClntStudents/ClntQuestionPaperList?menuId=9). The labels are fixed as of this snapshot. Recheck dates and update the latest held index with each schedule update. Term selection is independent of document availability.

## Curated links

The dashboard uses ca.json and cma.json. Each record has a source key for its public institute index. The public app ships only the curated records. A student clicks an ordinary link to the original host, where browser and institute settings control downloading. PaperRush does not fetch or store these files. The footer device reader only processes a file the user selects locally.

| Level | Past questions | Suggested answers | Revision or practice | Mock or model |
|---|---|---|---|---|
| CA Foundation | 21 including three Hindi papers, Jun 2024–Sep 2026 | 8, May and Sep 2026 | 12 RTP, May and Sep 2026 and Jan 2027 | One course model collection |
| CA Intermediate | 48, May 2024–Sep 2026 | 12, May and Sep 2026 | 18 RTP plus one correction, May and Sep 2026 and Jan 2027 | Three Advanced Accounting mock pairs plus two model groups and Paper 3-A from May 2026 |
| CA Final | 42, May 2024–Nov 2026 | 6, May 2026 | 12 RTP plus one correction, May and Nov 2026 | Two model groups |
| CMA Foundation | 8, Jun and Dec 2026 | None linked | 4 PTP pairs | 16 MQP pairs |
| CMA Intermediate | 32, Jun 2025–Dec 2026 | None linked | 8 PTP pairs | 32 MQP pairs |
| CMA Final | 40, Jun 2025–Dec 2026 | None linked | 10 PTP pairs | 30 MQP pairs |

CA mock schedules and sign-in pages are excluded. ICAI model collections are separate from timed mock series. The Foundation English and Hindi links are distinct. A suggested answer may exist without a question. Missing links do not establish that no document exists. Advanced Accounting has three individually indexed BoS mock pairs. The [May schedule](https://resource.cdn.icai.org/84576bos210225b.pdf) confirms 8 March 2025 for Series I. The [September schedule](https://resource.cdn.icai.org/86421bos-aps1013-mtp-series-I-II-sep2025-exam.pdf) confirms 21 July and 4 August 2025 for Series I and II. The Series II answer heading says July, but the indexed paper date, series, subject and schedule agree on 4 August. Schedules are metadata sources only.

CMA revision uses Practice Test Papers scoped to Syllabus 2022. Model Question Papers are term-specific, with sets 1 and 2 for June and December 2026 except June Final where only set 1 was verified. The model menu uses the normal public form choices Foundation, Intermediate and Final for each term. Some answer files also include the questions. For June 2026 Final Paper 20A, the link under the Final group is used. The duplicate listing before Paper 13 is omitted.

## Verification


Install Python playwright and pymupdf. Run `playwright install chromium` or set CHROME to your local binary. Run `python live_test.py` after building for isolated tests, `python test.py` against the local HTTP server, or `python live_test.py --live` to compare public HTTPS bytes with dist and test those assets in Chromium. Run `python -m unittest -v test_checker` for offline discovery fixtures.

## Discovery and private review

Public HTML index routes are [ICAI examination announcements](https://www.icai.org/category/examination-students/1) and [ICMAI updates](https://www.icmai.in/ClntStudents/UpdateandAnnouncements). These indexes may omit papers or require a browser. An empty parse requires review. No link is followed, no PDF or authenticated route is requested and no result is automatically classified as a new paper.

Before any live scan, record the institute's permission and applicable terms for automated access, extraction and retention, the exact route, request frequency and expiry. Confirm any restrictions on derived metadata. Stop on any ambiguity or withdrawal. The script additionally checks robots.txt and rejects redirects, unexpected media, empty results and restricted access. Run at most once per day per host, including scheduled runs. Each invocation waits 15 seconds after robots before fetching a single approved index.

After permission, the maintainer can run `python checker.py --authorized ICAI` or substitute ICMAI on a private machine. The ignored .review folder contains local pending metadata with owner-only permissions on POSIX. Keep it outside backups shared with others. Compare the last successful snapshot, check titles and URLs as untrusted text and verify course, syllabus, paper, attempt, answer pairing and licensing independently. Missing links need review. Failed checks preserve previous records as unverified. After 30 days without a sighting they become stale. A changed title on the same URL replaces the pending title. Keep a private decision log. No public artefacts, issues, automatic approval or student ingestion are implemented.

The Actions job runs offline fixture tests on main pushes and daily at 02:37 UTC. Push events never scan live sources. For private review, review_groups accepts explicitly tagged records. Supply institute, syllabus, level, attempt, paper, type, language, series and set with explicit N/A for inapplicable fields. The helper keeps aggregates outside the subject menu, excludes notices and never fills missing roles from a different key. It is separate from raw index parsing. Live checks are disabled unless repository administrators set PAPERRUSH_ICAI_METADATA or PAPERRUSH_ICMAI_METADATA to permitted for the corresponding approved source. Remove the variable before expiry. Scheduled checks log only success or a generic review flag, discard candidates and have read-only permissions. To review privately, run the local mode instead of a scheduled scan that day. Do not put candidate reports, agreements or private keys in this public repo. A real release requires authenticated maintainer review through GitHub, protected branches, independent code review and an explicit approved-only export separate from this checker.

## Before official publication

Obtain documented rights from each rights holder for each applicable paper, answer, revision and supplement. Record permitted copying, storage, hosting, in-app display, redistribution, downloads, attribution, territory, term and revocation requirements separately. Public availability alone is insufficient. For remote rendering require authorized direct access, browser CORS support and suitable integrity and type checks. Never bypass controls. Add a withdrawal process and verify expiry before deployment. Until these gates are met official content is external only.
