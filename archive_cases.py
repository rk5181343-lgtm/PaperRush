"""Expected metadata only, in ICAI paper-number order. No PDF requests."""
CASES = {
  "September 2026": [
    "94131bos-aps4903-int-sep2026-p1.pdf",
    "94157bos-aps4903-int-sep2026-p2.pdf",
    "94185bos-aps4903-int-sep2026-p3.pdf",
    "94186bos-aps4903-int-sep2026-p4.pdf",
    "94207bos-aps4903-int-sep2026-p5.pdf",
    "94309bos-aps4903-int-sep2026-p6.pdf"
  ],
  "May 2026": [
    "92099bos-aps4903-int-may2026-p1.pdf",
    "92143bos-aps4903-int-may2026-p2.pdf",
    "92144bos-aps4903-int-may2026-p3.pdf",
    "92190bos-aps4903-int-may2026-p4.pdf",
    "92223bos-aps4903-int-may2026-p5.pdf",
    "92261bos-aps4903-int-may2026-p6.pdf"
  ],
  "January 2026": [
    "90276bos-aps3856-int-jan2026-p1.pdf",
    "90277bos-aps3856-int-jan2026-p2.pdf",
    "90292bos-aps3856-int-jan2026-p3.pdf",
    "90301bos-aps3856-int-jan2026-p4.pdf",
    "90667bos-aps3856-int-jan2026-p5.pdf",
    "90369bos-aps3856-int-jan2026-p6.pdf"
  ],
  "September 2025": [
    "88187bos-aps2271-int-p1-sep2025.pdf",
    "88188bos-aps2271-int-p2-sep2025.pdf",
    "88227bos-aps2271-int-p3-sep2025.pdf",
    "88318bos-aps2271-int-p4-sep2025.pdf",
    "88273bos-aps2271-int-p5-sep2025.pdf",
    "88294bos160925.pdf"
  ],
  "May 2025": [
    "85767bos-aps471-int-p1.pdf",
    "85778bos-aps471-int-p2.pdf",
    "85835bos-aps471-int-p3.pdf",
    "86049bos-aps471-int-p4.pdf",
    "86050bos-aps471-int-p5.pdf",
    "86051bos-aps471-int-p6.pdf"
  ],
  "January 2025": [
    "84035bos67735.pdf",
    "84075bos67789.pdf",
    "84221bos67894-p3.pdf",
    "84222bos67894-p4.pdf",
    "84223bos67894-p5.pdf",
    "84224bos67894-p6.pdf"
  ],
  "September 2024": [
    "82175bos66213.pdf",
    "82193bos66232.pdf",
    "82205bos66245.pdf",
    "82219bos66270.pdf",
    "82232bos66294.pdf",
    "82246bos66313.pdf"
  ],
  "May 2024": [
    "80139bos64251.pdf",
    "80143bos64255.pdf",
    "80214bos64362.pdf",
    "80257bos64413.pdf",
    "80289bos64445.pdf",
    "80550bos64734.pdf"
  ]
}

def destination(term, number):
    return 'https://resource.cdn.icai.org/' + CASES[term][number-1]
