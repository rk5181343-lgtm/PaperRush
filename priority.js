(() => {
  const dialog = document.getElementById("priorityDialog"),
    body = document.getElementById("priorityBody"),
    trigger = document.getElementById("priorityOpen");
  let cache,
    version = 0;
  function clear() {
    version++;
    body.replaceChildren();
    delete body.dataset.status;
  }
  window.resetPriority = () => {
    if (dialog.open) dialog.close();
    clear();
  };
  document.getElementById("priorityClose").onclick = window.resetPriority;
  dialog.oncancel = clear;
  dialog.onclick = (e) => {
    if (e.target === dialog && e.clientX < dialog.getBoundingClientRect().left)
      window.resetPriority();
  };
  function add(parent, tag, text, cls) {
    const el = document.createElement(tag);
    el.textContent = text;
    if (cls) el.className = cls;
    parent.append(el);
    return el;
  }
  function link(parent, label, url) {
    if (!url || !url.startsWith("https://")) return;
    const a = add(parent, "a", label);
    a.href = url;
    a.target = "_blank";
    a.rel = "noopener noreferrer";
  }
  function show(data, s) {
    body.replaceChildren();
    add(body, "span", course + " · " + level.value + " · " + data.asOf);
    add(body, "h2", subject.value);
    const verified = s.status === "verified";
    if (!verified) add(body, "h3", "Revision priorities not yet verified");
    add(
      body,
      "p",
      verified
        ? "Historical study order only. This cannot forecast an exam. Cover every chapter, including C."
        : s.reason,
    );
    add(body, "p", s.applicability);
    add(
      body,
      "b",
      s.sources.length + " original exam papers · opens externally",
    );
    for (const item of s.sources) {
      const row = add(body, "div", "", "prSource");
      link(row, item.attempt, item.url);
      if (item.mcqUrl !== item.url) link(row, "MCQs", item.mcqUrl);
      link(row, "Answers", item.answerUrl);
      if (item.printedMarks)
        add(row, "span", item.printedMarks + " printed marks");
    }
    link(body, "Syllabus reference", s.syllabusUrl);
    if (verified) {
      add(
        body,
        "p",
        "Printed marks include optional choices where applicable and may exceed selectable marks. Manual allocations have no independent second review.",
      );
      const notes = add(body, "details", "");
      add(notes, "summary", "How priorities are assigned");
      add(
        notes,
        "p",
        data.method.description +
          " Each section gives A and then B up to one third of its chapters each, rounded up. C covers the remainder.",
      );
      add(notes, "p", s.reason);
      add(
        body,
        "p",
        "Marks follow the dates above, oldest first. Frequency counts papers with marks.",
      );
      for (const section of s.sections) {
        if (s.sections.length > 1) add(body, "h3", section.name);
        const sorted = [...section.chapters].sort(
          (a, b) => b.mean - a.mean || b.appearance - a.appearance,
        );
        for (const [grade, label] of Object.entries({
          A: "Study first",
          B: "Study next",
          C: "Complete during revision",
        })) {
          const chapters = sorted.filter((c) => c.grade === grade);
          if (!chapters.length) continue;
          add(body, "h4", grade + " · " + label);
          for (const c of chapters) {
            const row = add(body, "div", "", "prChapter");
            add(row, "b", c.name);
            add(
              row,
              "span",
              "Mean " +
                Number(c.mean.toFixed(2)) +
                " · " +
                c.appearance +
                "/3 papers",
            );
            add(row, "div", "Marks  " + c.marks.join("  /  "));
          }
        }
      }
    }
    body.dataset.status = s.status;
  }
  trigger.onclick = async () => {
    clear();
    const token = version;
    body.textContent = "Loading revision history…";
    dialog.showModal();
    dialog.scrollTop = 0;
    try {
      cache ??= await fetch("priorities.json").then((r) => {
        if (!r.ok) throw Error();
        return r.json();
      });
      if (token !== version || !dialog.open) return;
      const group = cache.levels.find(
        (l) => l.course === course && l.levelIndex === level.selectedIndex,
      );
      const s = group.subjects.find(
        (x) =>
          x.subjectCode === subject.value.split(" ")[1] &&
          x.subjectIndex === subject.selectedIndex,
      );
      show(cache, s);
    } catch {
      if (token === version)
        body.textContent = "Revision history unavailable. Close and try again.";
    }
  };
})();
