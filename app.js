"use strict";
const $ = (id) => document.getElementById(id);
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
    types: ["PYQ", "RTP", "MTP"],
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
    types: ["PYQ", "PTP", "MQP"],
  },
};
const terms = [
  [
    "January 2027",
    "September 2026",
    "May 2026",
    "January 2026",
    "September 2025",
    "May 2025",
    "January 2025",
    "September 2024",
    "June 2024",
  ],
  [
    "January 2027",
    "September 2026",
    "May 2026",
    "January 2026",
    "September 2025",
    "May 2025",
    "January 2025",
    "September 2024",
    "May 2024",
  ],
  [
    "November 2026",
    "May 2026",
    "January 2026",
    "September 2025",
    "May 2025",
    "November 2024",
    "May 2024",
  ],
  ["December 2026", "June 2026"],
  ["December 2026", "June 2026", "December 2025", "June 2025"],
  ["December 2026", "June 2026", "December 2025", "June 2025"],
];
const names = {
  PYQ: "Past question papers",
  RTP: "Revision test papers",
  MTP: "Mock test papers",
  MQP: "Model question papers",
  PTP: "Practice test papers",
};
function read(k) {
  try {
    return localStorage.getItem("rush." + k);
  } catch {
    return null;
  }
}
function save(k, v) {
  try {
    localStorage.setItem("rush." + k, v);
  } catch {}
}
let course = read("course") === "CMA" ? "CMA" : "CA";
const level = $("level"),
  subject = $("subject"),
  attempt = $("attempt");
const index = () => level.selectedIndex + (course === "CA" ? 0 : 3);
const dateKey = () => course + "date" + level.value;
function choose(c) {
  course = c;
  save("course", c);
  for (const b of $("courses").children)
    b.setAttribute("aria-pressed", b.textContent === c);
  level.selectedIndex = ["0", "1", "2"].includes(read(c)) ? Number(read(c)) : 1;
  populate();
}
function populate() {
  const i = index(),
    dates = terms[i],
    subjects = options[course].subjects[level.selectedIndex];
  subject.replaceChildren(...subjects.map((s) => new Option(s, s)));
  subject.selectedIndex = Math.max(
    0,
    subjects.indexOf(read(course + level.value)),
  );
  attempt.replaceChildren(
    ...dates.map(
      (d) => new Option(d + (d === "January 2027" ? " · Upcoming" : ""), d),
    ),
  );
  const saved = read(dateKey()) || read(course + "date");
  attempt.value = dates.includes(saved) ? saved : dates[i < 2 ? 1 : 0];
  render();
}
function element(tag, txt, cls) {
  const e = document.createElement(tag);
  e.textContent = txt;
  if (cls) e.className = cls;
  return e;
}
function link(doc) {
  const a = element("a", "Open / download original ↗");
  a.href = doc.url;
  a.target = "_blank";
  a.rel = "noopener noreferrer";
  a.setAttribute(
    "aria-label",
    doc.role +
      " " +
      doc.series +
      " · " +
      doc.type +
      " · " +
      doc.term +
      " · Open / download original",
  );
  return a;
}
function row(box, doc) {
  const block = element("div", "", "doc");
  block.append(element("b", doc.role), link(doc));
  box.append(block);
}
function card(type, selected, number) {
  const box = element("section", "", "card");
  const tag = element("div", type, "tag");
  box.append(tag, element("h3", names[type]));
  const current = attempt.value,
    scoped = type === "PTP";
  let records = selected.filter(
    (d) =>
      d.paper === number && d.type === type && (scoped || d.term === current),
  );
  function appendModels() {
    box.append(element("b", "ICAI model papers · separate collection", "sub"));
    box.append(
      element("p", "Course or group material, independent of your attempt."),
    );
    const group = index() === 0 ? "all" : Number(number) <= 3 ? "I" : "II";
    const bundles = selected.filter(
      (d) =>
        d.type === type &&
        d.term === "Course" &&
        (d.paper === group ||
          (d.paper === number && terms[index()].indexOf(current) <= 2)),
    );
    for (const d of bundles) row(box, d);
  }
  if (type === "MTP" && !records.length) {
    box.append(
      element("p", "No verified mock series for this attempt.", "empty"),
    );
    const other = selected.find(
      (d) =>
        d.type === "MTP" && d.paper === number && d.term === "September 2025",
    );
    if (other) {
      const jump = element("button", "View September 2025 mocks →", "jump");
      jump.onclick = () => {
        attempt.value = other.term;
        attempt.onchange();
      };
      box.append(jump);
    }
    appendModels();
    return box;
  }
  box.append(
    element(
      "p",
      scoped ? "Syllabus 2022 · applies across attempts" : current,
      "term",
    ),
  );
  if (scoped)
    box.append(
      element("p", "ICMAI practice papers are shown here for revision."),
    );
  if (!records.length) {
    box.append(
      element(
        "p",
        current === "January 2027" && type === "PYQ"
          ? "Upcoming exam. No past paper yet."
          : "No verified paper for this selection.",
        "empty",
      ),
    );
    const alternatives = terms[index()].filter((t) =>
      selected.some(
        (d) =>
          d.type === type &&
          d.paper === number &&
          d.term === t &&
          d.role !== "Suggested answer",
      ),
    );
    if (alternatives.length) {
      const pick = element("button", "View " + alternatives[0] + " →", "jump");
      pick.onclick = () => {
        attempt.value = alternatives[0];
        attempt.onchange();
      };
      box.append(pick);
    }
    return box;
  }
  const series = [...new Set(records.map((d) => d.series))];
  if (series.length > 1) {
    const menu = element("div", "", "sets"),
      key = "series." + index() + "." + type + "." + current;
    const active = series.includes(read(key)) ? read(key) : series[0];
    for (const s of series) {
      const btn = element("button", s || "English");
      btn.setAttribute("aria-pressed", s === active);
      btn.onclick = () => {
        save(key, s);
        render();
        document
          .querySelector(".sets button[aria-pressed=true]")
          ?.focus({ preventScroll: true });
      };
      menu.append(btn);
    }
    box.append(menu);
    records = records.filter((d) => d.series === active);
  } else if (series[0]) box.append(element("b", series[0], "sub"));
  if (type === "MTP") {
    box.append(element("p", "Mock date · " + records[0].date));
    if (records[0].series === "Series II")
      box.append(
        element(
          "p",
          "The answer heading says July. Both papers are dated 4 August 2025.",
        ),
      );
  }
  for (const doc of records) row(box, doc);
  if (type === "MTP") appendModels();
  if (records.every((d) => d.role === "Suggested answer"))
    box.append(element("p", "Question paper unavailable."));
  if (!records.some((d) => /answer/i.test(d.role)))
    box.append(element("p", "No separate answer link verified.", "missing"));
  return box;
}
function render() {
  resetPriority();
  const i = index(),
    num = subject.value.split(" ")[1];
  $("summary").textContent = subject.value;
  $("scope").textContent =
    (i < 3 ? "ICAI · New Scheme" : "ICMAI · Syllabus 2022") +
    " · " +
    level.value;
  $("warning").textContent = [
    ...(i === 5 ? ["Paper 20 is one elective. Select 20A, 20B or 20C."] : []),
    ...(attempt.selectedIndex > (i < 2 ? 1 : 0)
      ? ["Earlier attempt. Check the current syllabus."]
      : []),
  ].join(" ");
  const selected = papers.filter((d) => d.level === i);
  $("dashboard").replaceChildren(
    ...options[course].types.map((t) => card(t, selected, num)),
  );
}
for (const c of ["CA", "CMA"]) {
  const b = element("button", c);
  b.onclick = () => choose(c);
  $("courses").append(b);
}
level.onchange = () => {
  save(course, level.selectedIndex);
  populate();
};
subject.onchange = () => {
  save(course + level.value, subject.value);
  render();
};
attempt.onchange = () => {
  save(dateKey(), attempt.value);
  render();
};
choose(course);
