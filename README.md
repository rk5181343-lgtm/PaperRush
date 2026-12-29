# PaperRush

Every paper. One tap.


Static sample prototype. Open index.html directly or serve the folder with python -m http.server 8000. Deploy index.html, style.css, app.js and vercel.json to Vercel with no build command. No keys, login or external runtime dependencies.

## Catalogue snapshot · 29 December 2026

[CA Foundation](https://www.icai.org/post/foundation-nset), [Intermediate](https://www.icai.org/post/19156) and [Final](https://www.icai.org/post/final-nset) list 4, 6 and 6 papers respectively. [CMA Syllabus 2022](https://cdn.icmai.in/upload/students/Syllabus2022/Curriculum_2022.pdf#page=1) lists 4, 8 and 10 choices respectively. Paper 20 is a choice of one elective.

Selected recent and announced terms use [ICAI announcements](https://www.icai.org/category/examination-students/1), [January 2027](https://www.icai.org/post/24478), [May 2027](https://resource.cdn.icai.org/95537exam-may27announ.pdf), [ICMAI December 2026](https://cdn.icmai.in/upload/about/JournalTopic/24_20261116084109.pdf) and [earlier CMA terms](https://www.icmai.in/ClntStudents/ClntQuestionPaperList?menuId=9). The labels are fixed as of this snapshot. Recheck dates and update the latest held index with each schedule update. Term selection is independent of document availability.

Four original exercise templates demonstrate eight subject selections. PYQ is an example of the format only, including for upcoming terms. Other subjects have an empty shelf. Preferences and review decisions use localStorage. Approve, reject or reset the third answer for a selection in Admin demo. Authentication, shared data and official checks are disconnected. The viewer interprets text operators from its own two-page ASCII PDFs only.

## Checks

Install Python playwright and pymupdf, then run playwright install chromium and python test.py. Set CHROME for another Chromium executable. Pass the deployment URL as an optional argument. live_test.py checks the published sample files against disk via curl using system TLS trust, then feeds those responses to Playwright. Run from the project directory.

## Permission and future pipeline

No ICAI or ICMAI files are included. Obtain documented rights for discovery, display, reproduction and download separately before enabling any official materials. Use only authorized public feeds or permitted links. Respect access controls, rates and terms. Keep restricted files out of storage and disable downloads without explicit rights.

After permission, schedule a deterministic daily job with separate ICAI and ICMAI metadata adapters. Validate allowlisted source URLs, course, level, subject code, syllabus revision, attempt, type, role, pair ID, rights and timestamps. Deduplicate by canonical source ID and revision, plus content digest only when authorized. Stage changes as pending and quarantine conflicts. Require authenticated role-based server review for corrected tags and approval or rejection with audit history. Publish approved records only. Show recent verification from successful checks, distinguish missing answers and stale syllabus versions, preserve previous records on failed checks, and withdraw revoked material. Use a maintained PDF viewer for authorized general documents. No AI API is needed.
