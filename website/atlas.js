"use strict";
const byId = id => document.getElementById(id);
const district = byId("district");
const period = byId("period");
const labels = ["0–2 m", "2–5 m", "5–10 m", "10–20 m", "20–30 m", "30–45 m", ">45 m"];
const fmt = new Intl.NumberFormat("en", { maximumFractionDigits: 2 });
const month = new Intl.DateTimeFormat("en", { month: "short", year: "numeric", timeZone: "UTC" });

function element(tag, text, className) {
  const el = document.createElement(tag);
  if (text !== undefined) el.textContent = text;
  if (className) el.className = className;
  return el;
}

function bar(value, i) {
  const row = element("div", undefined, "band");
  const track = element("span", undefined, "track");
  const fill = element("i");
  fill.style.width = value + "%";
  track.append(fill);
  row.append(element("span", labels[i]), track, element("strong", fmt.format(value) + "%"));
  return row;
}

function render() {
  const name = district.value;
  const area = SURVEY.areas[name];
  const survey = area.surveys[period.value];
  byId("region").textContent = area.region;
  byId("place").textContent = name;
  byId("selection").textContent = name + ", " + period.selectedOptions[0].text + ", " + survey.n + " wells";
  byId("bands").replaceChildren(...survey.bands.map(bar));
  byId("source").textContent = "CGWB yearbook · " + survey.table + " · page " + survey.page;
  const facts = [
    ["Wells analysed", survey.n],
    ["Observed depths", fmt.format(survey.min) + "–" + fmt.format(survey.max) + " m"],
    ["Share in 20 m+ bands", fmt.format(survey.deep) + "%"],
    ["2023 rainfall", area.rain === null ? "Unavailable" : fmt.format(area.rain) + " mm"],
  ];
  byId("facts").replaceChildren(...facts.map(([key, value]) => {
    const row = element("div", undefined, "fact");
    row.append(element("dt", key), element("dd", value));
    return row;
  }));
  const result = SURVEY.holdout.districts[name];
  byId("history-local").textContent = name + " · January 2024 seasonal estimate " +
    fmt.format(HISTORY.estimates[name]) + "%, yearbook observation " + fmt.format(result.actual) + "%.";
  byId("local").textContent = name + " · January estimate " + fmt.format(result.estimated) +
    "%, observed " + fmt.format(result.actual) + "%, previous survey " + fmt.format(result.previous) + "%.";
}

Object.keys(SURVEY.areas).forEach(name => district.add(new Option(name, name)));
SURVEY.periods.forEach(key => period.add(new Option(month.format(new Date(key + "-01T00:00:00Z")), key)));
period.value = SURVEY.holdout.targetMonth;
for (const [label, value] of [["Linear model", SURVEY.holdout.modelMAE], ["Carry-forward", SURVEY.holdout.persistenceMAE]]) {
  const block = element("div", undefined, "score");
  block.append(element("b", fmt.format(value) + " pp"), element("small", label + " · mean absolute error"));
  byId("scores").append(block);
}
district.addEventListener("change", render);
const difference = SURVEY.holdout.modelMAE - SURVEY.holdout.persistenceMAE;
byId("result").textContent = difference === 0 ? "Both methods had the same average error." :
  (difference > 0 ? "Carrying November forward" : "The linear model") +
  " reduced average error by " + fmt.format(Math.abs(difference)) + " percentage points across " +
  Object.keys(SURVEY.areas).length + " districts.";
period.addEventListener("change", render);
byId("history-data").textContent = fmt.format(HISTORY.measurements) + " depth readings form " +
  fmt.format(HISTORY.campaigns) + " district survey summaries. On the original January yearbook comparison, " +
  "mean error was " + fmt.format(HISTORY.january.estimate) + " percentage points for the seasonal model, " +
  fmt.format(HISTORY.january.original_ols) + " for linear regression and " + fmt.format(HISTORY.january.previous) +
  " for carry-forward.";
byId("history-holdout").textContent = "Across " + HISTORY.cases + " historical test cases from January 2022 through January 2024, " +
  "average error was " + fmt.format(HISTORY.holdout.estimate) + " percentage points for the seasonal model and " +
  fmt.format(HISTORY.holdout.previous) + " for carry-forward.";
byId("history-forward").textContent = "On a separate pre-monsoon 2024 check, the frozen model's error was " +
  fmt.format(HISTORY.forward.estimate) + " percentage points, compared with " + fmt.format(HISTORY.forward.previous) +
  " for carry-forward. Changing well coverage limits comparisons across campaigns.";
render();
