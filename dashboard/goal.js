/* SDG 17 dashboard. Every figure shown comes from data.js, which src/build.py writes. */
(function () {
  "use strict";
  const { el, lineChart, bars, placeList, at, guess, SHAPES, dates } = window.SDGKit;
  const D = window.SDG_DATA, H = D.head;
  const $ = (id) => document.getElementById(id);
  const money = (v) => { const a = Math.abs(v), s = v < 0 ? "−" : ""; return a >= 1 ? `${s}$${a.toFixed(1)} billion` : `${s}$${Math.round(a * 1000)} million`; };
  const FLOWS = [["sent", "Sent home", "var(--c1)"], ["aid", "Aid", "var(--c2)"], ["fdi", "Investment", "var(--c3)"], ["debt", "Debt payments (out)", "var(--c4)"]];

  guess({ shape: SHAPES.coin[0], size: SHAPES.coin[1], columns: 20, truth: H.share, near: 5,
    reveal: [`It is about $${H.share} of every $100.`, `Aid and foreign investment together make up the other $${100 - H.share}.`] });

  /* Four flows in one country */
  const picker = $("country");
  placeList(picker, D, (id, c) => id in D.countries && FLOWS.slice(0, 3).every(([k]) => (c.s[k] || []).length > 3));
  let chart;
  function draw() {
    const c = D.countries[picker.value], got = FLOWS.filter(([k]) => at(c.s[k], H.year) !== null);
    $("says").textContent = `${c.name} in ${H.year}: ` + (got.map(([k, n]) => `${n.toLowerCase()} ${money(at(c.s[k], H.year))}`).join(", ") || "no figures") + ".";
    const series = FLOWS.filter(([k]) => (c.s[k] || []).length).map(([k, n, colour]) => ({ name: n, colour, values: c.s[k], dash: k === "debt" }));
    const view = { series, from: 2000, to: 2025, rest: H.year, height: 330, format: money, max: Math.max(...series.flatMap((s) => s.values.map((v) => v[1]))),
      tick: (t) => (t === 0 ? "0" : Math.abs(t) >= 1 ? `${t}bn` : `${+(t * 1000).toFixed(1)}m`), label: `${c.name}: money sent home, aid, investment and debt payments since 2000, in US dollars.` };
    if (chart) chart.update(view); else chart = lineChart($("lines"), view);
  }
  picker.value = "KEN"; picker.addEventListener("change", draw); draw();

  /* Largest flow, by region */
  const rows = D.compared.map(([id, sent, aid, fdi, debt]) => ({ id, region: D.countries[id].region, name: D.countries[id].name, sent, aid, fdi, debt }));
  const order = ["SSF", "LCN", "ECS", "EAS", "MEA", "SAS"].filter((r) => rows.some((x) => x.region === r));
  bars($("first"), { rows: order.map((r) => { const here = rows.filter((x) => x.region === r);
    const count = (k) => here.filter((x) => x[k] === Math.max(x.sent, x.aid, x.fdi)).length;
    return { name: D.regions[r].name, strong: r === "SSF", values: FLOWS.slice(0, 3).map(([k, n, colour]) => ({ value: count(k), text: `${n}: ${count(k)}`, colour })) }; }) });

  /* Debt payments against aid */
  const region = $("region");
  for (const r of order) region.append(el("option", { value: r }, D.regions[r].name));
  const debt = () => bars($("debt"), { rows: rows.filter((x) => x.region === region.value).sort((a, b) => b.debt - a.debt)
    .map((x) => ({ name: x.name, strong: x.id === "KEN", values: [{ value: Math.max(0, x.debt), text: `${money(x.debt)} debt`, colour: "var(--c4)" }, { value: Math.max(0, x.aid), text: `${money(x.aid)} aid`, colour: "var(--c2)" }] })) });
  region.addEventListener("change", debt); debt();

  $("dates").textContent = dates(D.sources);
})();
