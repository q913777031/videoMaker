// 风格 B · 真 3D：three.js 程序化建模，画面是时间 t 的纯函数（逐帧 seek），节拍时刻来自 timeline.json（实测拍点）。
// 0–8 拍：3D 云下雨 + 立体“70%”，第 4 拍云飞走太阳弹出，第 6 拍盖章；8–16 拍：镜头下摇到赌桌，两块下注区弹出，
// 第 12–14 拍筹码落定（落定帧 = 拍点）；16 拍起：礼物盒落桌，悬念“看到最后开奖”。
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { FontLoader } from 'three/addons/loaders/FontLoader.js';
import { TextGeometry } from 'three/addons/geometries/TextGeometry.js';

const W = 1080, H = 1920;
const clamp01 = x => (x < 0 ? 0 : x > 1 ? 1 : x);
const lerp = (a, b, k) => a + (b - a) * k;
const easeOut = x => 1 - Math.pow(1 - clamp01(x), 3);
const easeIn = x => Math.pow(clamp01(x), 3);
const easeInOut = x => { x = clamp01(x); return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const back = (x, s = 1.9) => { x = clamp01(x) - 1; return 1 + (s + 1) * x * x * x + s * x * x; };

let TL;
const B = i => TL.beats[i];
const since = (t, i) => t - B(i);
const P = (t, i, d = 0.35, e = easeOut) => e(clamp01(since(t, i) / d));

window.AC = { ready: false, error: null };

async function boot() {
  TL = await (await fetch('./timeline.json?' + Date.now())).json();
  const font = await new Promise((res, rej) => new FontLoader().load(
    '../../../ac3d/node_modules/three/examples/fonts/helvetiker_bold.typeface.json', res, undefined, rej));
  await document.fonts.load('900 60px NotoSansSC');
  await document.fonts.load('700 60px NotoSansSC');

  const renderer = new THREE.WebGLRenderer({ canvas: document.getElementById('gl'), antialias: true, alpha: true,
    preserveDrawingBuffer: true });
  renderer.setPixelRatio(1);
  renderer.setSize(W, H, false);
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.setClearColor(0x000000, 0);

  const scene = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(40, W / H, 0.1, 100);
  scene.add(new THREE.HemisphereLight(0xffffff, 0xd8c8b8, 1.6));
  const sunL = new THREE.DirectionalLight(0xffffff, 2.2);
  sunL.position.set(4, 10, 6);
  sunL.castShadow = true;
  sunL.shadow.mapSize.set(1024, 1024);
  Object.assign(sunL.shadow.camera, { left: -8, right: 8, top: 8, bottom: -8 });
  scene.add(sunL);

  const mat = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.55, metalness: 0.05, ...o });
  const box = (w, h, d, r, m) => { const x = new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 4, r), m); x.castShadow = x.receiveShadow = true; return x; };

  // 地面
  const ground = new THREE.Mesh(new THREE.CircleGeometry(30, 64), mat(0xF3E3D0, { roughness: 0.95 }));
  ground.rotation.x = -Math.PI / 2;
  ground.position.y = -1.6;
  ground.receiveShadow = true;
  scene.add(ground);

  // 云 + 雨
  const cloud = new THREE.Group();
  for (const [x, y, z, r] of [[-0.9, 0, 0, 0.75], [0, 0.35, 0, 1.0], [0.9, 0, 0, 0.7], [0.3, -0.1, 0.5, 0.7], [-0.4, -0.1, 0.5, 0.65]]) {
    const s = new THREE.Mesh(new THREE.SphereGeometry(r, 32, 24), mat(0xF4F8FF, { roughness: 0.9 }));
    s.position.set(x, y, z);
    s.castShadow = true;
    cloud.add(s);
  }
  scene.add(cloud);
  const drops = [];
  const dropGeo = new THREE.CapsuleGeometry(0.05, 0.28, 4, 8);
  for (let i = 0; i < 26; i++) { const d = new THREE.Mesh(dropGeo, mat(0x4A9BFF, { roughness: 0.2 })); scene.add(d); drops.push(d); }

  // 太阳
  const sun = new THREE.Group();
  sun.add(new THREE.Mesh(new THREE.SphereGeometry(0.85, 32, 24), mat(0xFFC93C, { emissive: 0xFFA800, emissiveIntensity: 0.6 })));
  for (let i = 0; i < 10; i++) {
    const c = new THREE.Mesh(new THREE.ConeGeometry(0.16, 0.55, 12), mat(0xFFB020, { emissive: 0xFF9900, emissiveIntensity: 0.5 }));
    const a = i / 10 * Math.PI * 2;
    c.position.set(Math.cos(a) * 1.3, Math.sin(a) * 1.3, 0);
    c.rotation.z = a - Math.PI / 2;
    sun.add(c);
  }
  scene.add(sun);

  // 立体 70%
  const tg = new TextGeometry('70%', { font, size: 1.0, depth: 0.38, curveSegments: 8, bevelEnabled: true,
    bevelThickness: 0.06, bevelSize: 0.04, bevelSegments: 4 });
  tg.center();
  const seventy = new THREE.Mesh(tg, mat(0x2F7BFF, { roughness: 0.35 }));
  seventy.castShadow = true;
  scene.add(seventy);

  // 赌桌、下注区、筹码、礼物盒
  const table = new THREE.Group();
  const felt = box(5.6, 0.4, 3.6, 0.18, mat(0x1E8A5A, { roughness: 0.9 }));
  felt.position.y = -0.2;
  table.add(felt);
  const rim = box(5.9, 0.3, 3.9, 0.15, mat(0x8A5A2B));
  rim.position.y = -0.38;
  table.add(rim);
  scene.add(table);
  const pads = [[-1.35, 0xFF5C8A], [1.35, 0x3FB6FF]].map(([x, c]) => {
    const p = box(2.3, 0.14, 2.3, 0.06, mat(c, { roughness: 0.6 }));
    p.position.set(x, 0.07, 0.2);
    table.add(p);
    return p;
  });
  const chipGeo = new THREE.CylinderGeometry(0.42, 0.42, 0.14, 40);
  const chips = TL.chips.map(([b, z], i) => {
    const m = new THREE.Mesh(chipGeo, mat([0xE53935, 0x1E5BFF, 0xFFC93C][b % 3], { roughness: 0.4 }));
    m.castShadow = true;
    const stripe = new THREE.Mesh(new THREE.TorusGeometry(0.3, 0.035, 8, 40), mat(0xffffff));
    stripe.rotation.x = Math.PI / 2;
    stripe.position.y = 0.075;
    m.add(stripe);
    table.add(m);
    return { m, b, z, k: TL.chips.slice(0, i).filter(c => c[1] === z).length };
  });
  const gift = new THREE.Group();
  gift.add(box(1.5, 1.3, 1.5, 0.1, mat(0x8E5BFF)));
  const lid = box(1.66, 0.32, 1.66, 0.08, mat(0xA77BFF));
  lid.position.y = 0.78;
  gift.add(lid);
  const rb1 = box(0.26, 1.36, 1.56, 0.04, mat(0xFFD54F)); gift.add(rb1);
  const rb2 = box(1.56, 1.36, 0.26, 0.04, mat(0xFFD54F)); gift.add(rb2);
  const bow = new THREE.Mesh(new THREE.TorusKnotGeometry(0.22, 0.07, 64, 8, 2, 3), mat(0xFFD54F));
  bow.position.y = 1.05;
  gift.add(bow);
  gift.traverse(o => { if (o.isMesh) o.castShadow = true; });
  table.add(gift);

  // DOM 文字层
  const ui = document.getElementById('ui');
  const el = (css) => { const e = document.createElement('div'); e.className = 't'; Object.assign(e.style, css); ui.appendChild(e); return e; };
  const SH = '0 6px 0 rgba(20,40,90,0.25)';
  const head = el({ left: '70px', top: '160px', transform: 'translate(0,-50%)', font: '700 34px NotoSansSC', color: '#2A4A7A' });
  head.textContent = '了不起的概率思维 · 01';
  const title = el({ left: '540px', top: '360px', font: '900 76px NotoSansSC', color: '#1F3D6B', textShadow: SH });
  const result = el({ left: '540px', top: '1180px', font: '900 60px NotoSansSC', color: '#fff', background: '#2FBF71',
    padding: '10px 40px', borderRadius: '40px', boxShadow: '0 10px 30px rgba(0,0,0,0.15)' });
  result.textContent = '结果：没下雨';
  const stamp = el({ left: '720px', top: '760px', font: '900 104px NotoSansSC', color: '#E53935', border: '12px solid #E53935',
    padding: '0 30px', borderRadius: '26px', background: 'rgba(255,255,255,0.88)' });
  stamp.textContent = '报错了？';
  const ask = el({ left: '540px', top: '420px', font: '900 120px NotoSansSC', color: '#1F3D6B', textShadow: SH });
  ask.textContent = '你押哪个？';
  const labels = ['预报错了', '预报没错'].map((s, i) => { const e = el({ font: '900 54px NotoSansSC', color: '#fff',
    background: ['#E8467A', '#1E8FE0'][i], padding: '6px 30px', borderRadius: '36px',
    boxShadow: '0 8px 20px rgba(0,0,0,0.18)' }); e.textContent = s; return e; });
  const reveal = el({ left: '540px', top: '420px', font: '900 110px NotoSansSC', color: '#7B3FF2', textShadow: SH });
  reveal.textContent = '看到最后 · 开奖';
  const cap = el({ left: '540px', top: '1560px', font: '900 66px NotoSansSC', color: '#fff', lineHeight: '92px',
    background: 'rgba(20,30,60,0.78)', padding: '16px 50px', borderRadius: '30px' });
  const flash = el({ left: '0', top: '0', width: W + 'px', height: H + 'px', transform: 'none', background: '#fff' });

  const v = new THREE.Vector3();
  function proj(obj, dy = 0) {
    obj.getWorldPosition(v);
    v.y += dy;
    v.project(cam);
    return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H];
  }
  const show = (e, a, s = 1, rot = 0) => { e.style.opacity = a; e.style.transform = `translate(-50%,-50%) rotate(${rot}deg) scale(${s})`; };

  function seek(t) {
    // 相机：0–8 拍看天空，第 8 拍下摇到赌桌，第 16 拍推近
    const k8 = easeInOut(clamp01(since(t, 8) / 0.6));
    const k16 = easeInOut(clamp01(since(t, 16) / 0.8));
    let px = 0, py = lerp(lerp(2.8, 6.0, k8), 5.2, k16), pz = lerp(lerp(17, 10.8, k8), 9.4, k16);
    let ty = lerp(lerp(2.0, -0.6, k8), -0.3, k16);
    let shake = 0;
    for (const [b, amp] of [[6, 0.16], [0, 0.06], [16, 0.08]]) { const d = since(t, b); if (d >= 0 && d < 0.3) shake = amp * (1 - d / 0.3); }
    px += Math.sin(t * 90) * shake; py += Math.cos(t * 70) * shake;
    const beatPush = TL.pulse ? 0 : 0;
    cam.position.set(px, py, pz + beatPush);
    cam.lookAt(0, ty, 0);

    // 云与雨
    const kf = clamp01(since(t, 4) / 0.5);
    cloud.position.set(lerp(-1.4, 6, easeIn(kf)), 3.6 + 0.08 * Math.sin(t * 2) + 2 * easeIn(kf), 0);
    cloud.scale.setScalar(lerp(0.8, 0.5, kf));
    cloud.visible = kf < 1;
    drops.forEach((d, i) => {
      const ph = (t * 1.4 + i * 0.137) % 1;
      d.position.set(-2.3 + (i % 7) * 0.28 + (i * 0.17 % 0.3), 3.0 - ph * 4.2, -0.3 + (i % 3) * 0.3);
      d.visible = kf < 0.3;
      d.scale.setScalar(1 - kf);
    });
    // 太阳
    const ks = since(t, 4) >= 0 ? back(clamp01(since(t, 4) / 0.45)) : 0;
    const up = 7 * easeIn(clamp01(since(t, 8) / 0.5));
    sun.position.set(-1.4, 3.7 + 0.1 * Math.sin(t * 2.4) + up, 0);
    sun.scale.setScalar(Math.max(0.001, ks));
    sun.rotation.z = t * 0.8;
    sun.visible = ks > 0;
    // 70%
    const k7 = since(t, 2) >= 0 ? back(clamp01(since(t, 2) / 0.35)) : 0;
    seventy.position.set(1.35, 3.3 + up, 0.4);
    seventy.scale.setScalar(Math.max(0.001, k7));
    seventy.rotation.y = -0.25 + 0.12 * Math.sin(t * 1.3);
    seventy.visible = k7 > 0;

    // 下注区与筹码
    table.position.set(0, 0, 0);
    pads.forEach((p, i) => { const s = since(t, 10 + i) >= 0 ? back(clamp01(since(t, 10 + i) / 0.3)) : 0; p.scale.set(Math.max(0.001, s), 1, Math.max(0.001, s)); p.visible = s > 0; });
    for (const c of chips) {
      const d = since(t, c.b);
      const x = (c.z ? 1.35 : -1.35) + (c.k % 2 ? 0.4 : -0.3), z = 0.25 + (c.k % 2 ? -0.3 : 0.25);
      const yRest = 0.21 + c.k * 0.02;
      c.m.visible = d >= -0.4;
      if (d < 0) { const k = 1 + d / 0.4; c.m.position.set(x, lerp(5.5, yRest, easeIn(k)), z); c.m.rotation.set(t * 6, 0, t * 4); }
      else { c.m.position.set(x, yRest + 0.5 * Math.exp(-d * 8) * Math.abs(Math.sin(d * 14)), z); const s = Math.exp(-d * 6); c.m.rotation.set(0.6 * s * Math.sin(d * 20), d * 0.5, 0); }
    }
    // 礼物盒：第 16 拍落桌，之后每拍一跳
    const dg = since(t, 16);
    gift.visible = dg >= -0.4;
    let gy = 0.65;
    if (dg < 0) gy = lerp(7, 0.65, easeIn(1 + dg / 0.4));
    else gy += 0.35 * Math.exp(-dg * 7) * Math.abs(Math.sin(dg * 12));
    const sinceBeat = t - TL.beats.filter(b => b <= t).pop();
    if (dg > 0.5) gy += 0.12 * Math.exp(-sinceBeat * 9);
    gift.position.set(0, gy * 0.8, 1.5);
    gift.rotation.y = 0.5 + dg * 0.6;
    gift.scale.setScalar(0.75 * (dg >= 0 ? 1 + 0.15 * Math.exp(-sinceBeat * 8) * (dg > 0.5) : 1));

    renderer.render(scene, cam);

    // DOM
    const n = Math.floor(4 * clamp01(since(t, 0) / Math.max(0.01, B(1) - B(0) + 0.2)));
    title.textContent = '明天 · 降水概率'.slice(0, Math.max(2, Math.round(9 * clamp01((t - B(0)) / (B(1.0 + 0) - B(0) + 0.35)))));
    show(title, clamp01(t / 0.2) * (1 - P(t, 8, 0.3)), 1 + 0.2 * (1 - P(t, 0, 0.2)));
    show(result, P(t, 4, 0.2) * (1 - P(t, 8, 0.3)), 0.6 + 0.4 * (since(t, 4) >= 0 ? back(clamp01(since(t, 4) / 0.3)) : 0));
    const ds = since(t, 6);
    show(stamp, ds >= 0 ? clamp01(ds / 0.1) * (1 - P(t, 8, 0.3)) : 0, ds >= 0 ? 1.7 - 0.7 * easeIn(clamp01(ds / 0.14)) : 1, -10);
    show(ask, since(t, 8) >= 0 ? 1 - P(t, 16, 0.25) : 0, since(t, 8) >= 0 ? back(clamp01(since(t, 8) / 0.3)) : 0);
    labels.forEach((e, i) => {
      const [x, y] = proj(pads[i], 0.1);
      e.style.left = x + 'px'; e.style.top = (y - 170) + 'px';
      show(e, since(t, 10 + i) >= 0 ? 1 : 0, since(t, 10 + i) >= 0 ? back(clamp01(since(t, 10 + i) / 0.3)) : 0);
    });
    show(reveal, since(t, 16) >= 0 ? 1 : 0, since(t, 16) >= 0 ? back(clamp01(since(t, 16) / 0.35)) : 0);
    const c = TL.captions.find(([a, b]) => t >= B(a) && t < (b < TL.beats.length ? B(b) : 1e9));
    cap.innerHTML = c ? c[2].split('|').join('<br>') : '';
    cap.style.opacity = c ? 1 : 0;
    let fl = 0;
    for (const [b, pk] of [[0, 0.55], [6, 0.4], [16, 0.4]]) { const d = since(t, b); if (d >= 0 && d < 0.18) fl = Math.max(fl, pk * (1 - d / 0.18)); }
    flash.style.opacity = fl;
  }
  window.AC.seek = seek;
  window.AC.info = () => ({ end: TL.end });
  seek(0);
  window.AC.ready = true;
}

boot().catch(e => { window.AC.error = String(e && e.stack || e); });
