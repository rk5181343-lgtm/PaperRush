"use strict";
const $ = (id) => document.getElementById(id);
const modal = document.querySelector("dialog:not(#localReader)");
const options = {
  CA: {
    subjects: [
      [
        "Paper 1 · Accounting",
        "Paper 2 · Business Laws",
        "Paper 3 · Quantitative Aptitude",
        "Paper 4 · Business Economics",
      ],
      [
        "Paper 1 · Advanced Accounting",
        "Paper 2 · Corporate and Other Laws",
        "Paper 3 · Taxation",
        "Paper 4 · Cost and Management Accounting",
        "Paper 5 · Auditing and Ethics",
        "Paper 6 · Financial Management and Strategic Management",
      ],
      [
        "Paper 1 · Financial Reporting",
        "Paper 2 · Advanced Financial Management",
        "Paper 3 · Advanced Auditing, Assurance and Professional Ethics",
        "Paper 4 · Direct Tax Laws & International Taxation",
        "Paper 5 · Indirect Tax Laws",
        "Paper 6 · Integrated Business Solutions (Multidisciplinary Case Study with Strategic Management)",
      ],
    ],
    types: ["Drill", "RTP", "MTP"],
  },
  CMA: {
    subjects: [
      [
        "Paper 1 · Fundamentals of Business Laws and Business Communication",
        "Paper 2 · Fundamentals of Financial and Cost Accounting",
        "Paper 3 · Fundamentals of Business Mathematics and Statistics",
        "Paper 4 · Fundamentals of Business Economics and Management",
      ],
      [
        "Paper 5 · Business Laws and Ethics",
        "Paper 6 · Financial Accounting",
        "Paper 7 · Direct and Indirect Taxation",
        "Paper 8 · Cost Accounting",
        "Paper 9 · Operations Management and Strategic Management",
        "Paper 10 · Corporate Accounting and Auditing",
        "Paper 11 · Financial Management and Business Data Analytics",
        "Paper 12 · Management Accounting",
      ],
      [
        "Paper 13 · Corporate and Economic Laws",
        "Paper 14 · Strategic Financial Management",
        "Paper 15 · Direct Tax Laws and International Taxation",
        "Paper 16 · Strategic Cost Management",
        "Paper 17 · Cost and Management Audit",
        "Paper 18 · Corporate Financial Reporting",
        "Paper 19 · Indirect Tax Laws and Practice",
        "Paper 20A · Strategic Performance Management and Business Valuation",
        "Paper 20B · Risk Management in Banking and Insurance",
        "Paper 20C · Entrepreneurship and Start Up",
      ],
    ],
    types: ["Drill", "MQP", "Practice"],
  },
};
// Reviewed hrefs from https://www.icai.org/post/question-papers-intermediate-course
// prettier-ignore
const icaiArchive = {
  "September 2026": {
    "1": "https://resource.cdn.icai.org/94131bos-aps4903-int-sep2026-p1.pdf",
    "2": "https://resource.cdn.icai.org/94157bos-aps4903-int-sep2026-p2.pdf",
    "3": "https://resource.cdn.icai.org/94185bos-aps4903-int-sep2026-p3.pdf",
    "4": "https://resource.cdn.icai.org/94186bos-aps4903-int-sep2026-p4.pdf",
    "5": "https://resource.cdn.icai.org/94207bos-aps4903-int-sep2026-p5.pdf",
    "6": "https://resource.cdn.icai.org/94309bos-aps4903-int-sep2026-p6.pdf"
  },
  "May 2026": {
    "1": "https://resource.cdn.icai.org/92099bos-aps4903-int-may2026-p1.pdf",
    "2": "https://resource.cdn.icai.org/92143bos-aps4903-int-may2026-p2.pdf",
    "3": "https://resource.cdn.icai.org/92144bos-aps4903-int-may2026-p3.pdf",
    "4": "https://resource.cdn.icai.org/92190bos-aps4903-int-may2026-p4.pdf",
    "5": "https://resource.cdn.icai.org/92223bos-aps4903-int-may2026-p5.pdf",
    "6": "https://resource.cdn.icai.org/92261bos-aps4903-int-may2026-p6.pdf"
  },
  "January 2026": {
    "1": "https://resource.cdn.icai.org/90276bos-aps3856-int-jan2026-p1.pdf",
    "2": "https://resource.cdn.icai.org/90277bos-aps3856-int-jan2026-p2.pdf",
    "3": "https://resource.cdn.icai.org/90292bos-aps3856-int-jan2026-p3.pdf",
    "4": "https://resource.cdn.icai.org/90301bos-aps3856-int-jan2026-p4.pdf",
    "5": "https://resource.cdn.icai.org/90667bos-aps3856-int-jan2026-p5.pdf",
    "6": "https://resource.cdn.icai.org/90369bos-aps3856-int-jan2026-p6.pdf"
  },
  "September 2025": {
    "1": "https://resource.cdn.icai.org/88187bos-aps2271-int-p1-sep2025.pdf",
    "2": "https://resource.cdn.icai.org/88188bos-aps2271-int-p2-sep2025.pdf",
    "3": "https://resource.cdn.icai.org/88227bos-aps2271-int-p3-sep2025.pdf",
    "4": "https://resource.cdn.icai.org/88318bos-aps2271-int-p4-sep2025.pdf",
    "5": "https://resource.cdn.icai.org/88273bos-aps2271-int-p5-sep2025.pdf",
    "6": "https://resource.cdn.icai.org/88294bos160925.pdf"
  },
  "May 2025": {
    "1": "https://resource.cdn.icai.org/85767bos-aps471-int-p1.pdf",
    "2": "https://resource.cdn.icai.org/85778bos-aps471-int-p2.pdf",
    "3": "https://resource.cdn.icai.org/85835bos-aps471-int-p3.pdf",
    "4": "https://resource.cdn.icai.org/86049bos-aps471-int-p4.pdf",
    "5": "https://resource.cdn.icai.org/86050bos-aps471-int-p5.pdf",
    "6": "https://resource.cdn.icai.org/86051bos-aps471-int-p6.pdf"
  },
  "January 2025": {
    "1": "https://resource.cdn.icai.org/84035bos67735.pdf",
    "2": "https://resource.cdn.icai.org/84075bos67789.pdf",
    "3": "https://resource.cdn.icai.org/84221bos67894-p3.pdf",
    "4": "https://resource.cdn.icai.org/84222bos67894-p4.pdf",
    "5": "https://resource.cdn.icai.org/84223bos67894-p5.pdf",
    "6": "https://resource.cdn.icai.org/84224bos67894-p6.pdf"
  },
  "September 2024": {
    "1": "https://resource.cdn.icai.org/82175bos66213.pdf",
    "2": "https://resource.cdn.icai.org/82193bos66232.pdf",
    "3": "https://resource.cdn.icai.org/82205bos66245.pdf",
    "4": "https://resource.cdn.icai.org/82219bos66270.pdf",
    "5": "https://resource.cdn.icai.org/82232bos66294.pdf",
    "6": "https://resource.cdn.icai.org/82246bos66313.pdf"
  },
  "May 2024": {
    "1": "https://resource.cdn.icai.org/80139bos64251.pdf",
    "2": "https://resource.cdn.icai.org/80143bos64255.pdf",
    "3": "https://resource.cdn.icai.org/80214bos64362.pdf",
    "4": "https://resource.cdn.icai.org/80257bos64413.pdf",
    "5": "https://resource.cdn.icai.org/80289bos64445.pdf",
    "6": "https://resource.cdn.icai.org/80550bos64734.pdf"
  }
};
const terms = {
  intermediate: ["May 2027", "January 2027", ...Object.keys(icaiArchive)],
  CA: [
    "May 2027",
    "January 2027",
    "September 2026",
    "May 2026",
    "January 2026",
  ],
  final: ["May 2027", "November 2026", "May 2026", "January 2026"],
  CMA: ["December 2026", "June 2026", "December 2025", "June 2025"],
};
const demos = {
  "CA Foundation": { 1: "profit", 3: "interest" },
  "CA Intermediate": { 1: "depreciation", 4: "cost" },
  "CMA Foundation": { 2: "profit", 3: "interest" },
  "CMA Intermediate": { 6: "profit", 8: "cost" },
};
let exercise;
const names = {
  Drill: "Practice exercise",
  RTP: "Revision test",
  MTP: "Mock test",
  MQP: "Model questions",
  Practice: "Practice set",
};
function read(key, def = "") {
  try {
    return localStorage.getItem("rush." + key) || def;
  } catch {
    return def;
  }
}
function save(key, value) {
  try {
    localStorage.setItem("rush." + key, value);
  } catch {
    document.querySelector("footer").firstChild.textContent =
      "Storage unavailable · ";
  }
}
let course = read("course") === "CMA" ? "CMA" : "CA",
  records,
  current,
  page,
  answer,
  zoom,
  url,
  key;
function populate(id, values, pref) {
  const field = $(id);
  field.replaceChildren(...values.map((v) => new Option(v, v)));
  field.selectedIndex = Math.max(0, values.indexOf(read(pref)));
}
function attemptKey() {
  return (
    course +
    "date" +
    (course === "CA" && $("level").value !== "Foundation"
      ? $("level").value
      : "")
  );
}
function subjects() {
  const final = course === "CA" && $("level").value === "Final";
  const available =
    terms[
      final
        ? "final"
        : course === "CA" && $("level").value === "Intermediate"
          ? "intermediate"
          : course
    ];
  const prior = $("attempt").value;
  const pref = attemptKey();
  populate("attempt", available, pref);
  if (!read(pref) && available.includes(prior)) $("attempt").value = prior;
  const latest = course === "CMA" ? 0 : final ? 1 : 2;
  if (!available.includes(read(pref)) && !available.includes(prior)) {
    $("attempt").selectedIndex = latest;
  }
  [...$("attempt").options].forEach((o, i) => {
    o.value = available[i];
    o.textContent =
      o.value +
      " · " +
      (i < latest ? "Upcoming" : i === latest ? "Latest held" : "Earlier");
    o.dataset.earlier = i > latest;
  });
  populate(
    "subject",
    options[course].subjects[$("level").selectedIndex],
    course + $("level").value,
  );
  shelf();
}
function choose(c) {
  course = c;
  save("course", c);
  $("courses").replaceChildren(
    ...Object.keys(options).map((value) => {
      const b = document.createElement("button");
      b.textContent = value;
      b.setAttribute("aria-pressed", value === course);
      b.onclick = () => choose(value);
      return b;
    }),
  );
  $("level").selectedIndex = ["0", "1", "2"].includes(read(c))
    ? Number(read(c))
    : 1;

  subjects();
}
$("level").onchange = () => {
  save(course, $("level").selectedIndex);
  subjects();
};
$("attempt").onchange = () => {
  save(attemptKey(), $("attempt").value);
  shelf();
};
$("subject").onchange = () => {
  save(course + $("level").value, $("subject").value);
  shelf();
};
function shelf() {
  const tags = [
    course,
    $("level").value,
    $("subject").value,
    $("attempt").value,
  ];
  key = tags.join("|");
  $("summary").textContent = tags.join(" · ");
  $("warning").textContent =
    $("attempt").selectedOptions[0].dataset.earlier === "true"
      ? "Earlier attempt. Check the current syllabus before using older material."
      : "";
  const number = tags[2].split(" ")[1];
  const eligible = course === "CA" && tags[1] === "Intermediate";
  const href = eligible && icaiArchive[tags[3]]?.[number];
  $("official").hidden = !eligible;
  $("original").hidden = !href;
  $("original").removeAttribute("href");
  if (href) $("original").href = href;
  $("originalTitle").textContent = tags[2] + " · " + tags[3];
  $("originalStatus").textContent = href
    ? "Previous year question paper (PYQ)"
    : "Upcoming attempt · No question paper yet.";
  exercise = demos[course + " " + tags[1]]?.[number];
  $("reader").hidden = $("admin").hidden = !exercise;
  $("hint").textContent =
    course === "CMA" && tags[1] === "Final"
      ? "Paper 20 is one elective. Choose 20A, 20B or 20C."
      : "";
  if (!exercise) {
    records = [];
    current = null;
    if (url) URL.revokeObjectURL(url);
    $("download").removeAttribute("href");
    $("paper").replaceChildren();
    $("list").innerHTML =
      '<section><b>No sample for this subject yet</b><p>No practice set is available for this selection.</p><button id="trySample">Try ' +
      course +
      " Foundation · Paper " +
      (course === "CA" ? 1 : 2) +
      "</button></section>";
    $("trySample").onclick = () => {
      $("level").selectedIndex = 0;
      save(course, 0);
      save(
        course + "Foundation",
        options[course].subjects[0][course === "CA" ? 0 : 1],
      );
      subjects();
    };
    return;
  }
  const approved = read(key) === "Approved";
  records = options[course].types.map((type, i) => ({
    type,
    tags,
    paired: i !== 2 || approved,
    seed:
      10 +
      i * 5 +
      $("attempt").selectedIndex * 3 +
      $("level").selectedIndex +
      $("subject").selectedIndex,
  }));
  $("list").replaceChildren(
    ...records.map((r, i) => {
      const row = document.createElement("article");
      row.innerHTML =
        "<i>" +
        (r.type === "Practice" ? "SET" : r.type) +
        "</i><div><b>" +
        names[r.type] +
        "</b><em>" +
        (r.paired
          ? i === 2
            ? "Locally approved"
            : "Answers paired"
          : "Answer missing") +
        " · Sample PDF · 2 pages</em></div><button>Open PDF</button>";
      row.querySelector("button").onclick = () => {
        openRecord(i);
        $("reader").focus({ preventScroll: true });
        $("reader").scrollIntoView({ block: "nearest" });
      };
      return row;
    }),
  );
  $("list").insertAdjacentHTML(
    "beforeend",
    "<p>Independent samples · Supplement unavailable</p>",
  );
  openRecord(0);
}
function openRecord(i) {
  current = records[i];
  page = 0;
  answer = false;
  zoom = 100;
  document
    .querySelectorAll("article")
    .forEach((row, j) => row.classList.toggle("active", j === i));
  $("title").textContent = current.type + " · Sample";
  $("pair").replaceChildren(
    ...[
      "Questions",
      current.paired ? "Suggested answers" : "Answer missing",
    ].map((label, j) => {
      const b = document.createElement("button");
      b.textContent = label;
      b.disabled = j && !current.paired;
      b.onclick = () => {
        answer = !!j;
        render();
      };
      return b;
    }),
  );
  render();
}
// Minimal ASCII PDF writer. Only internal, fixed-format sample text is supported.
function pdf() {
  const objects = [
    "<< /Type /Catalog /Pages 2 0 R >>",
    "<< /Type /Pages /Kids [4 0 R 6 0 R] /Count 2 >>",
    "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
  ];
  for (let n = 0; n < 2; n++) {
    const x = current.seed + n * 2;
    const math = exercise === "interest";
    const lines =
      exercise === "depreciation"
        ? [
            "A machine costs Rs " + x + "000. Residual value",
            "is zero. Its useful life is five years.",
            "Find annual straight-line depreciation.",
            "Annual charge = Cost / Useful life",
            "Rs " + x + "000 / 5 = Rs " + x * 200,
          ]
        : exercise === "cost"
          ? [
              "A batch has " + x + " units. Material costs Rs 40",
              "and labour costs Rs 20 per unit.",
              "Find the prime cost of the batch.",
              "Unit prime cost = Rs 40 + Rs 20",
              "Batch cost = " + x + " x 60 = Rs " + x * 60,
            ]
          : math
            ? [
                "An investment earns 5% simple interest.",
                "Principal is Rs " + x + "000. Term is two years.",
                "Find total interest for the term.",
                "Interest = Principal x Rate x Time",
                "Rs " + x + "000 x 0.05 x 2 = Rs " + x * 100,
              ]
            : [
                "A shop sells " + x + " units at Rs 80 each.",
                "Each unit costs Rs 50. Ignore other costs.",
                "Calculate the gross profit.",
                "Profit per unit = Rs 80 - Rs 50 = Rs 30",
                "Gross profit = " + x + " x 30 = Rs " + x * 30,
              ];
    const entries = [
      [18, 48, "PaperRush     /     ORIGINAL SAMPLE"],
      [
        14,
        85,
        current.tags.slice(0, 2).join("  /  ") + "  /  " + current.tags[3],
      ],
      [14, 116, current.tags[2].split(" · ")[0]],
      [12, 137, current.tags[2].split(" · ")[1]],
      [
        15,
        172,
        current.type +
          "   /   " +
          (answer ? "Suggested answer " : "Question ") +
          (n + 1),
      ],
      ...lines.slice(0, 3).map((s, i) => [15, 215 + i * 26, s]),
      ...(answer
        ? [
            [16, 332, lines[3]],
            [16, 360, lines[4]],
          ]
        : [[13, 330, "Show your working."]]),
      [12, 490, "Independent practice only. No official exam content."],
      [12, 516, "Page " + (n + 1) + " of 2"],
    ];
    const stream = entries
      .map(
        ([size, y, t]) =>
          "BT /F " + size + " Tf 24 " + (540 - y) + " Td (" + t + ") Tj ET\n",
      )
      .join("");
    objects.push(
      "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 400 540] /Resources << /Font << /F 3 0 R >> >> /Contents " +
        (5 + n * 2) +
        " 0 R >>",
      "<< /Length " + stream.length + " >>\nstream\n" + stream + "endstream",
    );
  }
  let data = "%PDF-1.4\n",
    xref = "xref\n0 8\n0000000000 65535 f \n";
  objects.forEach((o, i) => {
    xref += String(data.length).padStart(10, "0") + " 00000 n \n";
    data += i + 1 + " 0 obj\n" + o + "\nendobj\n";
  });
  return (
    data +
    xref +
    "trailer\n<< /Size 8 /Root 1 0 R >>\nstartxref\n" +
    data.length +
    "\n%%EOF"
  );
}
function render() {
  const data = pdf();
  if (url) URL.revokeObjectURL(url);
  url = URL.createObjectURL(new Blob([data], { type: "application/pdf" }));
  $("download").href = url;
  $("download").download =
    [
      "PaperRush",
      "sample",
      ...current.tags,
      current.type,
      answer ? "answers" : "questions",
    ].join("-") + ".pdf";
  // Render the exact text operators from our own generated PDF page.
  const stream = data.split("\nstream\n")[page + 1].split("endstream")[0];
  const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  svg.setAttribute("viewBox", "0 0 400 540");
  svg.style.width = zoom + "%";
  for (const [, size, y, t] of stream.matchAll(
    /\/F (\d+) Tf 24 (\d+) Td \((.*?)\) Tj/g,
  )) {
    const node = document.createElementNS(svg.namespaceURI, "text");
    node.setAttribute("x", 24);
    node.setAttribute("y", 540 - y);
    node.setAttribute("font-size", size);
    node.setAttribute("font-family", "Arial,sans-serif");
    node.setAttribute("fill", y > 490 || y == 368 ? "#00776f" : "#102c47");
    node.textContent = t;
    svg.append(node);
  }
  $("paper").replaceChildren(svg);
  $("count").textContent = page + 1 + " / 2";
  $("scale").textContent = zoom + "%";
  $("prev").disabled = !page;
  $("next").disabled = !!page;
  $("minus").disabled = zoom <= 75;
  $("plus").disabled = zoom >= 250;
  [...$("pair").children].forEach((b, j) =>
    b.setAttribute("aria-pressed", j === Number(answer)),
  );
}
$("prev").onclick = () => {
  page--;
  render();
};
$("next").onclick = () => {
  page++;
  render();
};
$("minus").onclick = () => {
  zoom -= 25;
  render();
};
$("plus").onclick = () => {
  zoom += 25;
  render();
};
$("back").onclick = () => $("list").querySelector(".active button").focus();
$("admin").onclick = () => {
  $("candidate").textContent =
    records[2].tags.join(" · ") + " · " + records[2].type + " answer";
  $("decision").textContent = read(key, "Pending review");
  modal.showModal();
};
function review(status) {
  save(key, status);
  $("decision").textContent = read(key, "Storage unavailable");
  shelf();
}
$("yes").onclick = () => review("Approved");
$("no").onclick = () => review("Rejected");
$("closeDialog").onclick = () => modal.close();
$("reset").onclick = () => review("Pending review");
choose(course);
