#!/usr/bin/env node
/* Dibuja .bbmodel animados en una hoja de contacto.
 * Uso: node render.cjs salida.png [--cols 5] [--size 300] [--dpr 1] [--label 0] celda...
 * Celda: id[:animacion[:segundos[:camara_en_grados[:lejos]]]]   ej. rey_goblin:special:0.5:60 (lejos 1.5 = se ve más campo)
 * Si la salida es un directorio, guarda cada celda por separado. */
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const args = process.argv.slice(2), out = args.shift(), opt = { cols: 5, size: 300, dpr: 1, label: 1 }, cells = [];
while (args.length) { const a = args.shift(); if (a.startsWith('--')) opt[a.slice(2)] = +args.shift(); else cells.push(a); }
const MODELS = path.join(__dirname, '../../src/main/resources/models');
const THREE_DIR = path.join(path.dirname(require.resolve('three', { paths: [__dirname, process.cwd()] })));

const PAGE = `<!doctype html><body style="margin:0;background:#3a3e4a"><script type="module">
import * as THREE from 'http://preview/three/three.module.js';
const rad = Math.PI / 180;
function channel(kf, t, def) {
  if (!kf || !kf.length) return def;
  if (t <= kf[0].time) return kf[0].v; const n = kf.length - 1; if (t >= kf[n].time) return kf[n].v;
  let i = 0; while (kf[i + 1].time <= t) i++;
  const a = kf[i], b = kf[i + 1], u = (t - a.time) / (b.time - a.time), p = kf[i - 1] || a, q = kf[i + 2] || b;
  return a.v.map((_, k) => { const v0 = (b.v[k] - p.v[k]) / 2, v1 = (q.v[k] - a.v[k]) / 2, d = a.v[k] - b.v[k];
    return (2 * d + v0 + v1) * u ** 3 + (-3 * d - 2 * v0 - v1) * u * u + v0 * u + a.v[k]; });
}
async function build(doc) {
  const img = await createImageBitmap(await (await fetch(doc.textures[0].source)).blob());
  const tex = new THREE.CanvasTexture((() => { const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; c.getContext('2d').drawImage(img, 0, 0); return c; })());
  tex.magFilter = tex.minFilter = THREE.NearestFilter; tex.generateMipmaps = false; tex.colorSpace = THREE.SRGBColorSpace;
  const lit = new THREE.MeshLambertMaterial({ map: tex, transparent: true, alphaTest: 0.05 }), glass = new THREE.MeshLambertMaterial({ map: tex, transparent: true, alphaTest: 0.05, depthWrite: false }), pen = tex.image.getContext('2d'), glow = new THREE.MeshBasicMaterial({ map: tex });
  const W = doc.resolution.width, H = doc.resolution.height, els = Object.fromEntries(doc.elements.map(e => [e.uuid, e])), bones = {};
  const order = ['east', 'west', 'up', 'down', 'south', 'north'];
  function cube(e, origin) {
    const s = [0, 1, 2].map(i => e.to[i] - e.from[i] + 2 * (e.inflate || 0)), g = new THREE.BoxGeometry(...s), uv = g.attributes.uv;
    order.forEach((f, i) => { const [u1, v1, u2, v2] = e.faces[f].uv; [[u1, v1], [u2, v1], [u1, v2], [u2, v2]].forEach(([u, v], k) => uv.setXY(i * 4 + k, u / W, 1 - v / H)); });
    const [u1, v1, u2, v2] = e.faces.north.uv, clear = pen.getImageData((u1 + u2) / 2 * img.width / W, (v1 + v2) / 2 * img.height / H, 1, 1).data[3] < 250;
    const m = new THREE.Mesh(g, clear ? glass : e.light_emission ? glow : lit), o = new THREE.Group(); if (clear) m.renderOrder = 1;
    o.position.set(...e.origin.map((v, i) => v - origin[i])); o.rotation.set(...e.rotation.map(v => v * rad), 'ZYX');
    m.position.set(...[0, 1, 2].map(i => (e.from[i] + e.to[i]) / 2 - e.origin[i])); o.add(m); return o;
  }
  function group(g, po) {
    const o = new THREE.Group(); o.userData = { p: g.origin.map((v, i) => v - po[i]), r: g.rotation }; bones[g.uuid] = o;
    for (const c of g.children) o.add(typeof c === 'string' ? cube(els[c], g.origin) : group(c, g.origin)); return o;
  }
  const root = new THREE.Group(); doc.outliner.forEach(g => root.add(group(g, [0, 0, 0])));
  const pose = (name, t) => { const an = doc.animations.find(a => a.name === name);
    if (an && an.loop === 'loop') t %= an.length;
    for (const [id, o] of Object.entries(bones)) {
      const ch = { rotation: [], position: [], scale: [] };
      for (const k of (an?.animators[id]?.keyframes || [])) { const d = k.data_points[0]; ch[k.channel].push({ time: k.time, v: [d.x, d.y, d.z] }); }
      Object.values(ch).forEach(l => l.sort((a, b) => a.time - b.time));
      const r = channel(ch.rotation, t, [0, 0, 0]), p = channel(ch.position, t, [0, 0, 0]), s = channel(ch.scale, t, [1, 1, 1]), u = o.userData;
      o.rotation.set((u.r[0] - r[0]) * rad, (u.r[1] - r[1]) * rad, (u.r[2] + r[2]) * rad, 'ZYX'); o.position.set(u.p[0] - p[0], u.p[1] + p[1], u.p[2] + p[2]); o.scale.set(...s); } };
  return { root, pose };
}
const cache = {};
window.draw = async (cells, S, cols, dpr) => {
  const rows = Math.ceil(cells.length / cols), r = window.R ||= new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  r.setPixelRatio(dpr); r.setSize(S * cols, S * rows); document.body.replaceChildren(r.domElement); r.setScissorTest(true); r.setClearColor('#3a3e4a');
  document.body.style.position = 'relative';
  for (let i = 0; i < cells.length; i++) {
    const [id, an = 'idle', t = '0', cam = '30', far = '1'] = cells[i].split(':');
    const m = cache[id] ||= await build(await (await fetch('http://preview/models/' + id + '.bbmodel')).json());
    const sc = new THREE.Scene(); sc.add(new THREE.HemisphereLight('#ffffff', '#8a86a0', 2.1)); const L = new THREE.DirectionalLight('#fff4e0', 1.9); sc.add(L, L.target);
    if (!m.box) { m.pose('idle', 0); m.root.updateMatrixWorld(true); m.box = new THREE.Box3().setFromObject(m.root); }
    m.pose(an, +t); sc.add(m.root);
    const c = m.box.getCenter(new THREE.Vector3()), z = m.box.getSize(new THREE.Vector3()), h = Math.max(z.y, z.x * .8, z.z * .62) * .66 * far;
    const k = new THREE.OrthographicCamera(-h, h, h * 1.1, -h * .9, 1, 2000), a = +cam * rad, el = 14 * rad;
    const dir = new THREE.Vector3(Math.sin(a) * Math.cos(el), Math.sin(el), -Math.cos(a) * Math.cos(el));
    k.position.copy(c).addScaledVector(dir, 500); k.lookAt(c); L.position.copy(c).add(new THREE.Vector3(Math.sin(a - .6) * 90, 120, -Math.cos(a - .6) * 90)); L.target.position.copy(c);
    const fl = new THREE.Mesh(new THREE.CircleGeometry(h * .8, 32).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#545a6c' })); fl.position.set(c.x, -.4, c.z); sc.add(fl);
    const x = i % cols * S, y = (rows - 1 - Math.floor(i / cols)) * S; r.setViewport(x, y, S, S); r.setScissor(x, y, S, S); r.render(sc, k);
    const d = document.createElement('div'); d.textContent = cells[i].split(':').filter((v, j) => j < 3 && v).join('  '); d.style.cssText = 'position:absolute;font:12px monospace;color:#fff;left:' + (x + 6) + 'px;top:' + (Math.floor(i / cols) * S + S - 18) + 'px'; if (!window.nolabel) document.body.append(d);
    sc.remove(m.root);
  }
};
window.ready = true;
</script>`;
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ deviceScaleFactor: opt.dpr });
  p.on('pageerror', e => { console.error('ERROR', e.message); process.exitCode = 1; });
  await p.route('http://preview/**', r => {
    const u = new URL(r.request().url()).pathname;
    if (u === '/') return r.fulfill({ contentType: 'text/html', body: PAGE });
    const f = u.startsWith('/three/') ? path.join(THREE_DIR, path.basename(u)) : path.join(MODELS, path.basename(u));
    r.fulfill({ body: fs.readFileSync(f), contentType: f.endsWith('.js') ? 'text/javascript' : 'application/json' });
  });
  await p.goto('http://preview/'); await p.waitForFunction('window.ready');
  const rows = n => Math.ceil(n / opt.cols); if (!opt.label) await p.evaluate('window.nolabel = true');
  if (out.endsWith('.png')) {
    await p.setViewportSize({ width: opt.cols * opt.size, height: rows(cells.length) * opt.size });
    await p.evaluate(([c, s, k, d]) => window.draw(c, s, k, d), [cells, opt.size, opt.cols, opt.dpr]);
    await p.screenshot({ path: out });
  } else {
    fs.mkdirSync(out, { recursive: true }); await p.setViewportSize({ width: opt.size, height: opt.size }); await p.evaluate('window.nolabel = true');
    for (const [i, c] of cells.entries()) { await p.evaluate(([c, s, d]) => window.draw([c], s, 1, d), [c, opt.size, opt.dpr]); await p.screenshot({ path: path.join(out, String(i).padStart(4, '0') + '.png') }); }
  }
  await b.close();
})();
