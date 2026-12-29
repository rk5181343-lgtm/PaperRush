(() => {
  const get = (id) => document.getElementById(id);
  const dialog = get("localReader"),
    input = get("device"),
    box = get("surface");
  let job,
    doc,
    page,
    zoom,
    serial = 0;
  function clear() {
    serial++;
    job?.destroy().catch(() => {});
    job = doc = null;
    get("controls").hidden = true;
    box.replaceChildren();
    get("notice").textContent = "";
  }
  get("openLocal").onclick = () => dialog.showModal();
  get("dismiss").onclick = () => dialog.close();
  dialog.onclose = () => {
    clear();
    input.value = "";
  };
  function failed() {
    clear();
    get("notice").textContent =
      "Could not open this PDF. Choose an unlocked, valid PDF up to 25 MB.";
  }
  async function draw() {
    const ticket = ++serial;
    try {
      const sheet = await doc.getPage(page);
      if (ticket !== serial) return;
      const canvas = document.createElement("canvas");
      const width = (Math.max(240, box.clientWidth) * zoom) / 100;
      const ratio = Math.min(devicePixelRatio, 2);
      const view = sheet.getViewport({
        scale: (width * ratio) / sheet.getViewport({ scale: 1 }).width,
      });
      if (!(view.width * view.height < 16000000 && view.height < 16000))
        throw Error();
      canvas.width = Math.ceil(view.width);
      canvas.height = Math.ceil(view.height);
      canvas.style.width = width + "px";
      canvas.setAttribute("aria-label", "PDF page " + page);
      await sheet.render({ canvas, viewport: view }).promise;
      if (ticket !== serial) return;
      box.replaceChildren(canvas);
      box.scrollTo(0, 0);
      get("position").textContent = page + " / " + doc.numPages;
      get("percent").textContent = zoom + "%";
      get("prior").disabled = page === 1;
      get("forward").disabled = page === doc.numPages;
      get("smaller").disabled = zoom <= 75;
      get("larger").disabled = zoom >= 200;
      get("controls").hidden = false;
      get("notice").textContent = "";
    } catch {
      if (ticket === serial) failed();
    }
  }
  for (const [id, step, delta] of [
    ["prior", -1, 0],
    ["forward", 1, 0],
    ["smaller", 0, -25],
    ["larger", 0, 25],
  ]) {
    get(id).onclick = () => {
      if (!doc) return;
      page = Math.min(doc.numPages, Math.max(1, page + step));
      zoom = Math.min(200, Math.max(75, zoom + delta));
      draw();
    };
  }
  input.onchange = async () => {
    clear();
    const ticket = serial,
      file = input.files[0];
    if (!file) return;
    get("notice").textContent = "Opening locally…";
    try {
      if (file.size > 25000000 || !file.size) throw Error();
      const data = new Uint8Array(await file.arrayBuffer());
      if (!new TextDecoder().decode(data.slice(0, 1024)).includes("%PDF-"))
        throw Error();
      const pdf = await import("./pdf.min.mjs");
      if (ticket !== serial) return;
      pdf.GlobalWorkerOptions.workerSrc = "./pdf.worker.min.mjs";
      const task = (job = pdf.getDocument({
        data,
        isEvalSupported: false,
        enableXfa: false,
        maxImageSize: 16000000,
        cMapUrl: new URL("cmaps/", location.href).href,
        cMapPacked: true,
        standardFontDataUrl: new URL("standard_fonts/", location.href).href,
        wasmUrl: new URL("wasm/", location.href).href,
      }));
      const loaded = await task.promise;
      if (ticket !== serial) return;
      doc = loaded;
      page = 1;
      zoom = 100;
      draw();
    } catch {
      if (ticket === serial) failed();
    }
  };
})();
