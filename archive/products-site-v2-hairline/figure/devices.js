/**
 * Devices: a laptop, a tablet and a phone standing in a row, back to front,
 * each screen leaning back a little. The laptop shows bars (Pulse BI), the
 * tablet a register of dots (ClassHQ), the phone two chat bubbles (Aisle).
 * The device under the pointer stands up and takes the bright edge; the ones
 * in front lean forward out of its way, staggered outwards from it. The
 * slider is the stagger, in ms.
 */
const {
  Cam, fillet, fit, open, poly, proj, rad, ringAt, rrect, rings, prism, facing,
  tdone, tset, tval, tween, disposer, mk, place, pointer, register,
} = HL;

const TK = 2.2, FWD = 16, LIFT = 8, DECK = 40;
// back to front: name, base y, left x, width, height, corner, bezel, rest lean
const DEV = [
  { name: "pulse bi", y: 0, x: 18, W: 108, H: 68, r: 4, b: 4, rest: -18, lift: 0 },
  { name: "classhq", y: 62, x: -8, W: 58, H: 76, r: 5, b: 5, rest: -12, lift: LIFT },
  { name: "aisle", y: 96, x: 64, W: 32, H: 62, r: 6, b: 3, rest: -10, lift: LIFT },
];
const BARS = [[10, 18], [26, 30], [42, 24], [58, 40], [74, 32]];

const rect = (W, H, r) => fillet([[0, 0], [W, 0], [W, H], [0, H]], [r, r, r, r]);
const box = (u0, v0, u1, v1, r) => fillet([[u0, v0], [u1, v0], [u1, v1], [u0, v1]], [r, r, r, r]).map(([u, v]) => [u, v]);

/** Device d at lean th and lift z: every path it draws, plus where its dots sit. */
function pose(P, d, th, z) {
  const s = Math.sin(rad(th)), c = Math.cos(rad(th));
  const w = (u, v) => P(d.x + u, d.y + v * s, v * c + z);
  const wb = (u, v) => P(d.x + u, d.y + v * s - TK * c, v * c + TK * s + z);
  const out = rect(d.W, d.H, d.r), b = d.b;
  const q = {
    back: poly(out.map((p) => wb(p[0], p[1]))),
    face: poly(out.map((p) => w(p[0], p[1]))),
    glass: poly(box(b, b * 1.6, d.W - b, d.H - b, Math.max(1, d.r - b / 2)).map((p) => w(p[0], p[1]))),
    marks: "", lead: "", dots: [],
  };
  if (d.name === "pulse bi") {
    q.marks = BARS.slice(0, 4).map(([u, h]) => poly(box(u, 12, u + 10, 12 + h, 1).map((p) => w(p[0], p[1])))).join("");
    const [u, h] = BARS[4];
    q.lead = poly(box(u, 12, u + 10, 12 + h, 1).map((p) => w(p[0], p[1])));
    q.marks += open([w(90, 18), w(90, 50)]) + open([w(86, 50), w(100, 50)]);
  } else if (d.name === "classhq") {
    for (let row = 0; row < 5; row++) for (let col = 0; col < 3; col++) q.dots.push(w(16 + col * 13, 16 + row * 11));
    q.marks = [16, 27, 38, 49, 60].map((v) => open([w(40, v), w(50, v)])).join("");
  } else {
    q.marks = poly(box(5, 30, 22, 40, 3).map((p) => w(p[0], p[1]))) + poly(box(10, 16, 27, 25, 3).map((p) => w(p[0], p[1])));
    q.dots.push(w(d.W / 2, d.H - 2.4));
  }
  return q;
}

function mount({ stage, svg, read }, value) {
  const bag = disposer();
  let stag = value;
  const C = Cam(45, 0.5, 1.8);
  const pts = [[-8, -30, 0], [130, -30, 0], [130, 104, 0], [-8, 104, 0], [126, -24, 70], [-8, 62, 80 + LIFT], [96, 112, 66 + LIFT], [18, 0, 70]];
  fit(C, pts, 200, 168);
  const P = proj(C), front = facing(C);
  const g = mk("g", {}, svg);

  // the laptop's deck lies flat in front of its screen and never moves
  const L = DEV[0], [ring, inner] = rings(L.x, L.y, L.x + L.W, L.y + DECK, 5, 1.6);
  const deck = mk("g", {}, g), dk = prism(P, front, ring, inner, 0, 3.2);
  mk("path", { d: dk.sil, class: "sil" }, deck);
  mk("path", { d: dk.crease, class: "nf lo" }, deck);
  mk("path", { d: poly(ringAt(P, rrect(L.x + 8, L.y + 5, L.x + L.W - 8, L.y + 24, 2, 4), 3.2)), class: "nf lo" }, deck);
  mk("path", { d: poly(ringAt(P, rrect(L.x + L.W / 2 - 15, L.y + 27, L.x + L.W / 2 + 15, L.y + 36, 2, 4), 3.2)), class: "nf lo" }, deck);

  const devs = DEV.map((d) => {
    const grp = mk("g", {}, g);
    const el = {
      back: mk("path", { class: "lo" }, grp), face: mk("path", { class: "sil" }, grp),
      glass: mk("path", { class: "nf lo" }, grp), marks: mk("path", { class: "nf" }, grp),
      lead: mk("path", { class: "nf hi" }, grp), dots: [],
    };
    const n = d.name === "classhq" ? 15 : d.name === "aisle" ? 1 : 0;
    for (let k = 0; k < n; k++) el.dots.push(mk("circle", { r: 1.3, class: "dot " + (d.name === "aisle" || [1, 5, 9, 13].includes(k) ? "off" : "m") }, grp));
    return { d, el, a: tween(d.rest), z: tween(0) };
  });

  function draw(i, th, z) {
    const { d, el } = devs[i], q = pose(P, d, th, z);
    for (const k of ["back", "face", "glass", "marks", "lead"]) el[k].setAttribute("d", q[k]);
    el.dots.forEach((e, k) => place(e, q.dots[k]));
  }

  // hit test on the REST pose: the device whose resting screen centre is nearest the pointer
  const centres = DEV.map((d) => {
    const s = Math.sin(rad(d.rest)), c = Math.cos(rad(d.rest));
    return P(d.x + d.W / 2, d.y + (d.H / 2) * s, (d.H / 2) * c);
  });
  const hit = ([x, y]) => {
    let best = -1, bd = 62 * 62;
    centres.forEach(([cx, cy], i) => { const dd = (x - cx) ** 2 + (y - cy) ** 2; if (dd < bd) { bd = dd; best = i; } });
    return best;
  };

  const B = register(stage, (_dt, now) => {
    let moving = false;
    devs.forEach((v, i) => { draw(i, tval(v.a, now), tval(v.z, now)); if (!tdone(v.a, now) || !tdone(v.z, now)) moving = true; });
    return moving;
  });
  bag.add(B.unregister);

  let act = -1;
  function setActive(a) {
    if (a === act) return;
    const now = performance.now(), from = a >= 0 ? a : act;
    act = a;
    devs.forEach((v, i) => {
      const delay = Math.abs(i - from) * stag;
      const th = a < 0 ? v.d.rest : i === a ? 0 : i > a ? FWD : v.d.rest - 8;
      tset(v.a, th, now, delay); tset(v.z, i === a ? v.d.lift : 0, now, delay);
      v.el.face.classList.toggle("hi", i === a);
    });
    devs[0].el.lead.classList.toggle("hi", a < 0);
    read.textContent = a < 0 ? "rest" : DEV[a].name;
    B.wake();
  }

  bag.add(pointer(stage, { move: (p) => setActive(hit(p)), leave: () => setActive(-1) }));
  bag.add(() => svg.replaceChildren());
  return { set: (v) => { stag = v; }, destroy: bag.dispose };
}

hairline({
  name: "devices",
  means: "A laptop, a tablet and a phone in a row: the one under the pointer stands up, and the ones in front lean out of its way.",
  rules: [1, 2, 4, 5],
  range: [0, 45, 90],
  tour: [[274, 135], [127, 135], [149, 209], null],
  mount,
});
