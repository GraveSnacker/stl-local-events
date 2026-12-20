(() => {
  const boot = window.STL_BOOTSTRAP || { mode: "signup", token: null };
  const form = document.getElementById("prefs-form");
  const placeSearch = document.getElementById("place-search");
  const placeResults = document.getElementById("place-results");
  const placeNote = document.getElementById("place-note");
  const previewSummary = document.getElementById("preview-summary");
  const eventList = document.getElementById("event-list");
  const calendarBox = document.getElementById("calendar-box");
  const calUrl = document.getElementById("cal-url");
  const appleBtn = document.getElementById("apple-btn");
  const googleBtn = document.getElementById("google-btn");
  const outlookBtn = document.getElementById("outlook-btn");
  const copyBtn = document.getElementById("copy-btn");
  const statusEl = document.getElementById("form-status");
  const countyStl = form.querySelector('input[name="county"][value="st-louis-county"]');
  const ssdBox = document.getElementById("ssd");
  let savedCalendar = null;
  let searchTimer = null;

  function selectedValues(name) {
    return Array.from(form.querySelectorAll(`input[name="${name}"]:checked`)).map((el) => el.value);
  }

  function currentSelection() {
    return {
      counties: selectedValues("county"),
      school_districts: selectedValues("sd"),
      municipalities: selectedValues("muni"),
      include_ssd: Boolean(ssdBox && ssdBox.checked),
      include_metro: Boolean(document.getElementById("metro")?.checked),
    };
  }

  function queryFromSelection(selection) {
    const params = new URLSearchParams();
    if (selection.counties.length) params.set("county", selection.counties.join(","));
    if (selection.school_districts.length) params.set("sd", selection.school_districts.join(","));
    if (selection.municipalities.length) params.set("muni", selection.municipalities.join(","));
    params.set("ssd", selection.include_ssd ? "1" : "0");
    params.set("metro", selection.include_metro ? "1" : "0");
    return params.toString();
  }

  function setStatus(message, kind) {
    statusEl.textContent = message || "";
    statusEl.className = "status" + (kind ? " " + kind : "");
  }

  function applyCalendar(links) {
    savedCalendar = links;
    calendarBox.hidden = false;
    calUrl.value = links.https;
    appleBtn.href = links.webcal;
    googleBtn.href = links.google;
    outlookBtn.href = links.outlook;
  }

  function renderEvents(events) {
    eventList.innerHTML = "";
    if (!events.length) {
      const empty = document.createElement("li");
      empty.className = "event-card";
      empty.innerHTML = "<p class='meta'>No upcoming meetings posted yet for the current selection.</p>";
      eventList.appendChild(empty);
      return;
    }
    events.forEach((event) => {
      const item = document.createElement("li");
      item.className = "event-card";
      const location = event.location ? event.location : "Location not listed";
      const source = event.source_url
        ? `<p class="meta"><a href="${event.source_url}" target="_blank" rel="noopener">Official source</a></p>`
        : "";
      item.innerHTML = `
        <h3></h3>
        <p class="meta when"></p>
        <p class="meta org"></p>
        <p class="meta loc"></p>
        ${source}
        <span class="tag"></span>
      `;
      item.querySelector("h3").textContent = event.title;
      item.querySelector(".when").textContent = event.when_label;
      item.querySelector(".org").textContent = event.org;
      item.querySelector(".loc").textContent = location;
      item.querySelector(".tag").textContent = event.scope_label || "";
      eventList.appendChild(item);
    });
  }

  async function refreshPreview() {
    const selection = currentSelection();
    const hasArea =
      selection.counties.length ||
      selection.school_districts.length ||
      selection.municipalities.length ||
      selection.include_ssd ||
      selection.include_metro;
    if (!hasArea) {
      previewSummary.textContent = "Select a county, school district, city council, SSD, or metro-wide events to preview listings.";
      calendarBox.hidden = true;
      eventList.innerHTML = "";
      return;
    }
    previewSummary.textContent = "Loading upcoming events…";
    const response = await fetch("/api/preview?" + queryFromSelection(selection));
    const data = await response.json();
    previewSummary.textContent = `${data.count} upcoming event${data.count === 1 ? "" : "s"} · times in Central Time`;
    renderEvents(data.events || []);
    if (boot.mode === "manage" && boot.token) {
      const origin = window.location.origin;
      const https = `${origin}/cal/${boot.token}.ics`;
      const webcal = https.replace(/^https?:/, "webcal:");
      applyCalendar({
        https,
        webcal,
        google: "https://calendar.google.com/calendar/r?cid=" + encodeURIComponent(webcal),
        outlook:
          "https://outlook.live.com/calendar/0/addfromweb?url=" +
          encodeURIComponent(https) +
          "&name=" +
          encodeURIComponent(data.calendar_name || "STL Local Events"),
      });
    } else if (!savedCalendar || boot.mode !== "manage") {
      applyCalendar(data.calendar);
    }
  }

  function checkValue(name, value) {
    const input = form.querySelector(`input[name="${name}"][value="${value}"]`);
    if (input) {
      input.checked = true;
      const group = input.closest("details");
      if (group) group.open = true;
    }
  }

  function queryMatches(hay, query) {
    if (!query) return true;
    let start = 0;
    while (true) {
      const idx = hay.indexOf(query, start);
      if (idx < 0) return false;
      const after = idx + query.length;
      if (!(/\d$/.test(query) && after < hay.length && /\d/.test(hay[after]))) return true;
      start = idx + 1;
    }
  }

  function bindListFilter(inputId, rootId) {
    const input = document.getElementById(inputId);
    const root = document.getElementById(rootId);
    if (!input || !root) return;
    input.addEventListener("input", () => {
      const q = input.value.trim().toLowerCase();
      root.querySelectorAll("[data-group]").forEach((group) => {
        let any = false;
        group.querySelectorAll("[data-filter-text]").forEach((choice) => {
          const match = queryMatches((choice.dataset.filterText || "").toLowerCase(), q);
          choice.hidden = !match;
          if (match) any = true;
        });
        group.hidden = Boolean(q) && !any;
        if (q && any) group.open = true;
      });
    });
  }

  async function runSearch() {
    const q = placeSearch.value.trim();
    if (q.length < 2) {
      placeResults.hidden = true;
      placeResults.innerHTML = "";
      return;
    }
    const response = await fetch("/api/places?q=" + encodeURIComponent(q));
    const data = await response.json();
    placeResults.innerHTML = "";
    if (!data.results.length) {
      placeResults.hidden = true;
      placeNote.hidden = false;
      placeNote.textContent = "No municipality or ZIP match. You can still choose areas manually.";
      return;
    }
    placeNote.hidden = true;
    data.results.forEach((place) => {
      const li = document.createElement("li");
      const button = document.createElement("button");
      button.type = "button";
      const districts = (place.district_names || []).join(", ");
      const munis = (place.municipality_names || []).join(", ");
      const extra = (place.other_districts || []).length
        ? ` Also served by ${place.other_districts.join(", ")}, which ${place.other_districts.length === 1 ? "is" : "are"} not in the current listings.`
        : "";
      button.innerHTML = `<strong></strong><small></small>`;
      button.querySelector("strong").textContent = place.name;
      button.querySelector("small").textContent =
        `${place.county_name}` +
        (districts ? ` · ${districts}` : "") +
        (munis ? ` · ${munis} council` : "") +
        extra;
      button.addEventListener("click", () => {
        checkValue("county", place.county);
        (place.districts || []).forEach((slug) => checkValue("sd", slug));
        (place.municipalities || []).forEach((slug) => checkValue("muni", slug));
        if (place.include_ssd) ssdBox.checked = true;
        placeSearch.value = place.name;
        placeResults.hidden = true;
        const notes = [];
        if (place.note) notes.push(place.note);
        if (extra) notes.push(extra.trim());
        if (!(place.districts || []).length) {
          notes.push("No listed school district matched this place. County, city council, and metro selections are still available.");
        }
        placeNote.hidden = notes.length === 0;
        placeNote.textContent = notes.join(" ");
        refreshPreview();
      });
      li.appendChild(button);
      placeResults.appendChild(li);
    });
    placeResults.hidden = false;
  }

  countyStl?.addEventListener("change", () => {
    if (countyStl.checked) ssdBox.checked = true;
  });

  form.addEventListener("change", (event) => {
    if (event.target && (event.target.id === "place-search" || event.target.classList.contains("list-filter"))) return;
    refreshPreview();
  });

  placeSearch.addEventListener("input", () => {
    clearTimeout(searchTimer);
    searchTimer = setTimeout(runSearch, 180);
  });

  bindListFilter("district-filter", "district-groups");
  bindListFilter("muni-filter", "muni-groups");

  copyBtn.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(calUrl.value);
      copyBtn.textContent = "Copied";
      setTimeout(() => { copyBtn.textContent = "Copy Link"; }, 1500);
    } catch (err) {
      calUrl.select();
      copyBtn.textContent = "Select and copy";
    }
  });

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const selection = currentSelection();
    const firstName = document.getElementById("first-name")?.value || "";
    if (boot.mode === "manage") {
      setStatus("Saving…");
      const response = await fetch("/api/manage/" + boot.token, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ...selection, first_name: firstName }),
      });
      const data = await response.json();
      if (!response.ok) {
        setStatus(data.error || "Could not save your areas.", "err");
        return;
      }
      applyCalendar(data.calendar);
      setStatus("Your areas were saved. Calendar and digest preferences are updated.", "ok");
      refreshPreview();
      return;
    }
    const email = document.getElementById("email")?.value.trim();
    if (!email) {
      setStatus("Enter an email address to save a weekly digest, or keep using the calendar feed above.", "err");
      return;
    }
    setStatus("Saving…");
    const response = await fetch("/api/subscribe", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, first_name: firstName, ...selection }),
    });
    const data = await response.json();
    if (!response.ok) {
      setStatus(data.error || "Could not save your subscription.", "err");
      return;
    }
    applyCalendar(data.calendar);
    setStatus("You are subscribed. Use the manage link in a future digest to change areas, or keep this calendar URL.", "ok");
    const manage = document.createElement("p");
    manage.className = "hint";
    manage.innerHTML = `Manage your areas: <a href="${data.manage_url}">Open manage page</a>`;
    statusEl.after(manage);
  });

  refreshPreview();
})();
