"""Reel "cena de supermercado" (padrão do vídeo modelo de 04/12/2026).

Uma câmera passeia por um hortifrúti montado em 3D com fotos reais dos mercados de Altamira
(texturas em estudio/assets/ambiente/, tiradas das fotos do app). A informação do LocalPrice
aparece dentro do ambiente, de forma natural: um cartaz pendurado no teto ou um celular na frente
da gôndola. Texto discreto no canto (efeito de digitação), ícones e trilha sem direitos.

Uso:  python3 -I estudio/cena.py estudio/conteudo/<id>.json
Saída: estudio/saida/<id>/<id>.mp4 e quadros.png. Campos do JSON no LEIAME (seção "Reel em cena").
"""
import json, os, sys, glob, html, re, subprocess, math, wave
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import vitrine, video

W, H, FPS = 1080, 1920, 30
VD, VF, LI = vitrine.VD, vitrine.VF, vitrine.LI

def url(p):
    return "file://" + os.path.join(AQUI, "assets", p)

def md(t):
    t = html.escape(t or "")
    t = re.sub(r"\*\*(.+?)\*\*", r'<em>\1</em>', t)
    t = re.sub(r"R\$ (?=\d)", "R$&nbsp;", t)
    return t.replace("\n", "<br>")

# ---------------------------------------------------------------- objetos que carregam a informação
def cartaz(c):
    itens = "".join(
        f'<div class="it"><div class="ph" style="background-image:url(\'{url("fotos-app/" + i["foto"])}\');background-position:{i.get("foco", "center")}"></div>'
        f'<small>{md(i.get("rotulo", ""))}</small><b class="{"bom" if k == 0 and c.get("destacar_primeiro", True) else ""}">{md(i["preco"])}</b>'
        f'<i>{md(i.get("nota", ""))}</i></div>'
        for k, i in enumerate(c["itens"]))
    return (f'<div class="cartaz"><div class="pil">{md(c.get("selo", "Preços da comunidade"))}</div>'
            f'<h2>{md(c["titulo"])}</h2><div class="its">{itens}</div>'
            f'<p class="nt">{md(c.get("nota", ""))}</p>'
            f'<div class="faixa"><span class="lg"><img src="{url("logos/02-horizontal-colorida.png")}"></span>'
            f'<span>{md(c.get("cta", "Compare no app"))}</span></div></div>')

def celular_obj(c):
    img = lambda p: url(p)
    return f'<div class="celobj">{vitrine.celular(c["tela"], img, 0, 0, 0, 440)}</div>'

# ---------------------------------------------------------------- página com a cena 3D
CSS = """
@font-face { font-family: Figtree; font-weight: 300 900; src: url("FONTES/Figtree-var.ttf"); }
@font-face { font-family: Inter; font-weight: 100 900; src: url("FONTES/Inter-var.ttf"); }
@font-face { font-family: Nunito; font-weight: 900; src: url("FONTES/Nunito-Black.ttf"); }
@font-face { font-family: Nunito; font-weight: 800; src: url("FONTES/Nunito-ExtraBold.ttf"); }
* { margin: 0; padding: 0; box-sizing: border-box; }
body { width: 1080px; height: 1920px; overflow: hidden; background: #140d08; }
#vp { position: absolute; inset: 0; perspective: 1000px; perspective-origin: 50% 44%; overflow: hidden;
  background: radial-gradient(120% 70% at 50% 40%, #3a2717 0%, #1a110a 70%); }
#cam { position: absolute; left: 540px; top: 845px; width: 0; height: 0; transform-style: preserve-3d; }
.f { position: absolute; left: 0; top: 0; transform-origin: 50% 50%; }
body.modo-objeto, body.modo-objeto #vp { background: transparent !important; }
body.modo-objeto .f, body.modo-objeto #vinheta { visibility: hidden; }
body.modo-fundo .placa, body.modo-fundo #hud, body.modo-fundo #fim, body.modo-fundo #aviso { visibility: hidden; }
.top { background-size: cover; background-position: center; box-shadow: inset 0 0 40px rgba(0,0,0,.45); }
.wood { background: linear-gradient(180deg, #8a5a33, #5b3a20); box-shadow: inset 0 0 0 4px #3e2714; }
.teto { background-color: #24180f;
  background-image: radial-gradient(circle at 50% 50%, rgba(255,236,190,1) 0 22px, rgba(255,214,150,.55) 24px, rgba(255,200,120,0) 90px);
  background-size: 420px 520px; }
.chao { background: linear-gradient(0deg, #9c8f7d, #6e6253 60%, #3f362c); }
.chao::after { content: ""; position: absolute; inset: 0; background-image: linear-gradient(90deg, rgba(0,0,0,.08) 2px, transparent 2px), linear-gradient(0deg, rgba(0,0,0,.08) 2px, transparent 2px); background-size: 240px 240px; }
.parede { background-color: #2b1d12; background-image: repeating-linear-gradient(180deg, rgba(0,0,0,0) 0 330px, #3b2716 330px 362px, rgba(255,230,180,.25) 362px 366px), url("AMB/prateleiras.jpg"); background-size: auto, 1400px 700px; background-repeat: repeat, repeat; }
.parede::after { content: ""; position: absolute; inset: 0; background: rgba(30,18,8,.35); }
.fundo { background: linear-gradient(180deg, #2a1c12 0%, #6b4a2c 45%, #caa678 60%, #7a5a3a 75%, #3a281a 100%); }
.fundo::before { content: ""; position: absolute; left: 0; right: 0; top: 46%; height: 22%; background-image: url("AMB/prateleiras.jpg"); background-size: auto 100%; opacity: .8; filter: blur(6px) brightness(1.1); }
.corda { background: linear-gradient(90deg, #ccc, #888); }
.placa { position: absolute; left: 0; top: 0; transform-style: preserve-3d; }
.cartaz { width: 840px; height: 1200px; background: #fff; border-radius: 22px; overflow: hidden; position: relative;
  box-shadow: 0 30px 80px rgba(0,0,0,.45); font-family: Figtree; color: #222; }
.cartaz .pil { position: absolute; left: 56px; top: 54px; background: LI; color: VD; font: 800 30px Figtree; padding: 10px 22px; border-radius: 30px; }
.cartaz h2 { position: absolute; left: 56px; top: 128px; right: 50px; font: 800 80px/1.0 Figtree; color: VD; letter-spacing: -3px; }
.cartaz h2 em { font-style: normal; color: VF; }
.cartaz .its { position: absolute; left: 46px; right: 46px; top: 370px; display: flex; gap: 24px; }
.cartaz .it { flex: 1; background: #F5F6F2; border-radius: 26px; padding: 14px 14px 16px; }
.cartaz .ph { height: 330px; border-radius: 18px; background-size: cover; }
.cartaz .it small { display: block; font: 700 26px/1.15 Figtree; margin-top: 12px; color: #333; }
.cartaz .it b { display: block; font: 800 62px/1.05 Figtree; color: #222; letter-spacing: -2px; white-space: nowrap; }
.cartaz .it b.bom { color: VF; }
.cartaz .it i { display: block; font: normal 500 22px Figtree; color: #666; }
.cartaz .nt { position: absolute; left: 56px; right: 56px; top: 935px; font: 500 22px/1.3 Inter; color: #666; }
.cartaz .faixa { position: absolute; left: 0; right: 0; bottom: 0; height: 160px; background: VF; display: flex; align-items: center; gap: 26px; padding: 0 46px; }
.cartaz .faixa span { font: 800 46px Figtree; color: LI; letter-spacing: -1px; }
.cartaz .faixa .lg { background: #fff; border-radius: 22px; padding: 10px 18px; }
.cartaz .faixa .lg img { height: 70px; display: block; }
.celobj { position: relative; width: 440px; transform: scale(1.5); transform-origin: 50% 0; }
body.modo-fundo #obj { visibility: hidden; }
body.pov #hud { bottom: auto; top: 110px; }
#obj.flut { position: absolute; transform-origin: 50% 0; z-index: 7; filter: drop-shadow(0 30px 50px rgba(0,0,0,.45)); }
#obj.pov { position: absolute; left: 320px; top: 430px; z-index: 7; filter: drop-shadow(0 40px 60px rgba(0,0,0,.55)); }
.celobj .cel { position: relative !important; }
/* camada de texto, como no modelo */
#hud { position: absolute; left: 60px; bottom: 250px; width: 900px; color: #fff; font-family: Figtree; z-index: 9; text-shadow: 0 2px 12px rgba(0,0,0,.55); }
#hud .t { font: 800 50px Figtree; letter-spacing: -1px; min-height: 60px; }
#hud .s { font: 500 30px/1.25 Figtree; margin-top: 6px; opacity: 0; }
#hud .ics { display: flex; gap: 42px; margin-top: 28px; opacity: 0; }
#hud .ic { width: 170px; font: 600 21px/1.2 Figtree; }
#hud .ic svg { display: block; margin-bottom: 8px; }
#fim { position: absolute; left: 0; right: 0; bottom: 120px; display: flex; flex-direction: column; align-items: center; gap: 22px; opacity: 0; z-index: 9; }
#fim .pl { background: LI; color: VD; font: 800 52px Figtree; padding: 24px 56px; border-radius: 30px; letter-spacing: -1px; box-shadow: 0 16px 40px rgba(0,0,0,.4); }
#fim .lg { background: #fff; border-radius: 28px; padding: 14px 26px; box-shadow: 0 16px 40px rgba(0,0,0,.4); }
#fim .lg img { height: 84px; display: block; }
#aviso { position: absolute; left: 60px; right: 60px; bottom: 50px; font: 500 22px/1.3 Inter; color: rgba(255,255,255,.85); z-index: 9; text-shadow: 0 1px 6px rgba(0,0,0,.7); }
#vinheta { position: absolute; inset: 0; z-index: 8; pointer-events: none;
  background: radial-gradient(40% 22% at 50% 44%, rgba(255,214,160,.28) 0%, rgba(255,214,160,0) 100%),
              radial-gradient(130% 90% at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.55) 100%),
              linear-gradient(0deg, rgba(0,0,0,.55) 0%, rgba(0,0,0,0) 35%); }
""".replace("VD", VD).replace("VF", VF).replace("LI", LI)

JS = r"""
const D = window.CFG; const cam = document.getElementById('cam');
const MODO = new URLSearchParams(location.search).get('modo') || 'tudo';
document.body.classList.add('modo-' + MODO);
const faces = [];   // {el, z} para o desfoque de profundidade
function face(x, y, z, w, h, rx, ry, cls, extra) {
  const e = document.createElement('div'); e.className = 'f ' + cls;
  e.style.width = w + 'px'; e.style.height = h + 'px';
  e.style.transform = `translate3d(${x - w / 2}px, ${y - h / 2}px, ${z}px) rotateY(${ry}deg) rotateX(${rx}deg)`;
  if (extra) Object.assign(e.style, extra);
  cam.appendChild(e); faces.push({ el: e, z: z, x: x, b: -1 }); return e;
}
// ---------- mundo (unidades em px; y para baixo; câmera olha para -z)
const TEX = D.texturas; let k = 0;
const MESA = 330, CHAO = 660, TETO = -1150;
if (!D.plate) {
const ZMIN = -5200, ZMAX = 900, PASSO = 330;
face(0, TETO, (ZMIN + ZMAX) / 2, 3200, ZMAX - ZMIN, -90, 0, 'teto');
face(0, CHAO, (ZMIN + ZMAX) / 2, 3200, ZMAX - ZMIN, 90, 0, 'chao');
face(-1450, (TETO + CHAO) / 2, (ZMIN + ZMAX) / 2, ZMAX - ZMIN, CHAO - TETO, 0, 90, 'parede');
face(1450, (TETO + CHAO) / 2, (ZMIN + ZMAX) / 2, ZMAX - ZMIN, CHAO - TETO, 0, -90, 'parede');
face(0, (TETO + CHAO) / 2, ZMIN, 2900, CHAO - TETO, 0, 0, 'fundo');
for (const lado of [-1, 1]) {
  for (let r = 0; r * PASSO < ZMAX - ZMIN - 400; r++) {
    const z = ZMAX - 300 - r * PASSO;
    for (let c = 0; c < 3; c++) {
      const x = lado * (430 + c * 290), y = MESA - c * 70;
      const t = TEX[(k++ * 7 + r) % TEX.length];
      face(x, y, z, 280, 310, 72, 0, 'top', { backgroundImage: `url('${t}')` });     // caixa inclinada para o corredor
      face(x, y + 60, z + 150, 280, 120, 0, 0, 'wood');                                  // frente da caixa
    }
    face(lado * 285, MESA + 150, z, 330, 340, 0, lado * 90, 'wood');                      // lateral da banca no corredor
  }
}
}
// ---------- objeto com a informação (cartaz pendurado ou celular)
const P = D.objeto; const placa = document.createElement('div'); placa.className = 'placa'; cam.appendChild(placa);
const obj = document.getElementById('obj');
if (P.pov) { obj.classList.add('pov'); document.body.classList.add('pov'); }
else if (D.plate) {   // cenário filmado: o cartaz é desenhado na tela e "chega perto" junto com a câmera do vídeo
  obj.classList.add('flut');
  for (const sx of [-1, 1]) { const c = document.createElement('div'); c.className = 'corda';
    Object.assign(c.style, { position: 'absolute', width: '5px', height: '3000px', left: (obj.offsetWidth / 2 + sx * obj.offsetWidth * 0.36 - 2) + 'px', top: '-3000px' }); obj.appendChild(c); }
}
else { placa.appendChild(obj); obj.style.position = 'absolute'; }
const OW = obj.offsetWidth, OH = obj.offsetHeight;
if (!P.pov && !D.plate) { obj.style.left = (-OW / 2) + 'px'; obj.style.top = (P.y - TETO) + 'px'; }
if (P.cordas) for (const s of [-1, 1]) {
  const c = document.createElement('div'); c.className = 'corda';
  Object.assign(c.style, { position: 'absolute', width: '4px', height: (P.y - TETO) + 'px', left: (s * OW * 0.36 - 2) + 'px', top: '0px' });
  placa.appendChild(c);
}
// ---------- linha do tempo
const lerp = (a, b, u) => a + (b - a) * u;
const ease = u => u <= 0 ? 0 : u >= 1 ? 1 : u * u * (3 - 2 * u);
function chave(arr, t) {           // arr = [[t, v], ...] com valores numéricos ou vetores
  if (t <= arr[0][0]) return arr[0][1];
  for (let i = 1; i < arr.length; i++) if (t <= arr[i][0]) {
    const [t0, a] = arr[i - 1], [t1, b] = arr[i], u = ease((t - t0) / (t1 - t0));
    return Array.isArray(a) ? a.map((v, j) => lerp(v, b[j], u)) : lerp(a, b, u);
  }
  return arr[arr.length - 1][1];
}
const hud = { t: document.querySelector('#hud .t'), s: document.querySelector('#hud .s'), i: document.querySelector('#hud .ics') };
const fim = document.getElementById('fim');
window.setT = function (t) {
  if (D.plate && !P.pov) {
    const sc = chave(D.escala, t), [px, py] = chave(D.pos, t), [rz0, ry0] = chave(D.balanco, t);
    obj.style.left = (px - OW / 2) + 'px'; obj.style.top = py + 'px';
    obj.style.transform = `perspective(1600px) rotateZ(${rz0 + Math.sin(t * 1.3) * 1.2}deg) rotateY(${ry0}deg) scale(${sc})`;
  }
  const [cx, cy, cz, yaw, pitch] = D.camera ? chave(D.camera, t) : [0, 0, 0, 0, 0];
  cam.style.transform = `rotateX(${pitch}deg) rotateY(${yaw}deg) translate3d(${-cx}px, ${-cy}px, ${-cz}px)`;
  const [rz, ry] = chave(D.balanco, t);
  const sw = Math.sin(t * 1.3) * 1.2;
  placa.style.transform = `translate3d(${P.x}px, ${TETO}px, ${P.z}px) rotateZ(${rz + sw}deg) rotateY(${ry}deg)`;
  if (P.pov) {   // celular na mão de quem faz as compras: entra por baixo, balança de leve com o passo
    const ent = ease(Math.min(1, Math.max(0, (t - 1.2) / 1.4))), saida = ease(Math.min(1, Math.max(0, (t - (D.dur - 3.6)) / 0.8)));
    const y = (1 - ent) * 1900 + saida * 1900 + Math.sin(t * 4.2) * 10, r = -5 + Math.sin(t * 2.1) * 1.6 + (1 - ent) * 10;
    obj.style.transform = `translateY(${y}px) rotate(${r}deg)`;
  }
  // texto do canto (digitação), ícones e fim
  const H = D.hud, n = Math.max(0, Math.min(H.titulo.length, Math.floor((t - H.t0) * 18)));
  hud.t.textContent = t >= H.t0 ? H.titulo.slice(0, n) + (n < H.titulo.length && Math.floor(t * 6) % 2 ? '▍' : '') : '';
  hud.s.style.opacity = Math.max(0, Math.min(1, (t - H.t0 - 1.0) * 2.5));
  hud.i.style.opacity = Math.max(0, Math.min(1, (t - H.t0 - 2.6) * 2.5));
  const sai = Math.max(0, Math.min(1, (t - (D.dur - 3.4)) * 2.5));
  document.getElementById('hud').style.opacity = 1 - sai;
  fim.style.opacity = sai; fim.style.transform = `translateY(${(1 - sai) * 30}px)`;
};
window.pronto = true;
"""

def montar(cfg):
    import vitrine as V
    texs = sorted(glob.glob(os.path.join(AQUI, "assets", "ambiente", "hortifruti", "*.jpg")))
    texs = ["file://" + t for t in texs]
    ob = cfg.get("objeto", {"tipo": "cartaz"})
    if ob["tipo"] == "cartaz":
        corpo = cartaz(cfg["cartaz"]); padrao = {"x": 120, "y": -420, "z": -1500, "cordas": True}
    elif ob["tipo"] == "celular":
        corpo = celular_obj(cfg["celular"]); padrao = {"x": 0, "y": -560, "z": -1600, "cordas": False, "pov": True}
    else:
        raise SystemExit("objeto desconhecido: " + ob["tipo"])
    P = {**padrao, **{k: v for k, v in ob.items() if k in ("x", "y", "z", "cordas", "pov")}}
    dur = cfg.get("dur", 15.0); z = P["z"]
    cy = P["y"] + 600 if ob["tipo"] == "cartaz" else P["y"] + 640   # altura do centro do objeto
    cams = {   # movimentos de câmera: [t, [x, y, z, yaw, pitch]]
        "aproxima": [[0, [-220, cy - 260, z + 2700, 5, 4]], [3.0, [-90, cy - 160, z + 1900, 2, 2]], [7.0, [P["x"] - 20, cy - 10, z + 330, 0, 0]],
                     [10.5, [P["x"] + 20, cy + 10, z + 300, -1, -1]], [dur, [P["x"] + 240, cy - 200, z + 2100, -5, 3]]],
        "passeio":  [[0, [-560, cy - 240, z + 3000, 12, 3]], [4.0, [-260, cy - 150, z + 1900, 6, 2]], [8.0, [P["x"] - 30, cy, z + 360, 1, 0]],
                     [11.0, [P["x"] + 30, cy + 10, z + 320, -2, -1]], [dur, [P["x"] + 520, cy - 180, z + 2200, -12, 3]]],
    }
    camera = cams[cfg.get("camera", "aproxima")]
    balanco = cfg.get("balanco", [[0, [2, -14]], [5, [1, -6]], [8, [-4, 12]], [11, [-7, 18]], [dur, [-2, 6]]])
    foco = cfg.get("foco_desfoque", [[0, 0.25], [4, 0.6], [7.5, 1.0], [11, 1.0], [dur, 0.45]])
    hudc = cfg.get("hud", {})
    hud = {"t0": hudc.get("t0", 1.6), "titulo": hudc.get("titulo", "LocalPrice")}
    icones = hudc.get("icones", [["camera", "Fotos das etiquetas"], ["pino", "Mercados de Altamira"], ["check", "Cadastro grátis"]])
    ics = "".join(f'<div class="ic">{vitrine.ico(i, 46, "#fff", 2)}{html.escape(l)}</div>' for i, l in icones)
    dados = {"texturas": texs, "objeto": P, "camera": camera, "balanco": balanco, "foco": foco, "hud": hud, "dur": dur}
    if cfg.get("cenario"):
        meta = CENARIOS[cfg["cenario"]]; fx, fy = meta["fuga"]
        dados.update(plate=True, camera=None,
            escala=cfg.get("escala", [[0, 0.2], [3, 0.34], [7, 0.7], [10, 0.78], [dur - 1.6, 1.2], [dur, 1.6]]),
            pos=cfg.get("pos", [[0, [fx, fy - 150]], [3, [fx * 0.6 + 216, fy - 260]], [7, [540, 320]], [10, [540, 300]], [dur - 1.6, [540, -420]], [dur, [540, -1300]]]),
            balanco=cfg.get("balanco", [[0, [2, -10]], [5, [1, -4]], [8, [-3, 10]], [11, [-5, 14]], [dur, [-2, 6]]]))
    css = CSS.replace("FONTES/", "file://" + os.path.join(AQUI, "assets", "fontes") + "/") \
             .replace("AMB/", "file://" + os.path.join(AQUI, "assets", "ambiente") + "/") + vitrine.CSS.split("/* celular */")[1].split("/* cartões")[0] \
        .replace("FONTES/", "")
    fimc = cfg.get("fim", {})
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<div id="vp"><div id="cam"></div></div>
<div id="obj">{corpo}</div>
<div id="vinheta"></div>
<div id="hud"><div class="t"></div><div class="s">{md(hudc.get("sub", ""))}</div><div class="ics">{ics}</div></div>
<div id="fim"><div class="pl">{md(fimc.get("cta", "localprice.com.br"))}</div><div class="lg"><img src="{url("logos/02-horizontal-colorida.png")}"></div></div>
<div id="aviso">{md(cfg.get("aviso", ""))}</div>
<script>window.CFG = {json.dumps(dados)};</script><script>{JS}</script></body></html>"""

CENARIOS = {   # vídeos de fundo (estudio/assets/ambiente/cenarios/), 14,5 s, câmera andando para frente
    "mercearia":        {"fuga": [540, 760], "secao": "mercearia (arroz, feijão, óleo, massas, enlatados)"},
    "padaria":          {"fuga": [380, 640], "secao": "padaria (pães, bolos, biscoitos, lanches)"},
    "hortifruti":       {"fuga": [620, 800], "secao": "hortifrúti (frutas, verduras, legumes)"},
    "frios-laticinios": {"fuga": [500, 900], "secao": "frios e laticínios (leite, queijo, iogurte, manteiga, congelados)"},
    "limpeza":          {"fuga": [540, 800], "secao": "limpeza (sabão, detergente, amaciante, água sanitária)"},
}

def _chave(arr, t):
    ease = lambda u: 0 if u <= 0 else 1 if u >= 1 else u * u * (3 - 2 * u)
    if t <= arr[0][0]: return arr[0][1]
    for i in range(1, len(arr)):
        if t <= arr[i][0]:
            (t0, a), (t1, b) = arr[i - 1], arr[i]; u = ease((t - t0) / (t1 - t0))
            return a + (b - a) * u
    return arr[-1][1]

def renderizar(cfg, out_dir, rapido=None):
    """Duas passadas por quadro: o ambiente (meia resolução, desfocado em Python, como foco de lente)
    e o objeto + textos (nítidos, fundo transparente), compostos e enviados ao ffmpeg."""
    from playwright.sync_api import sync_playwright
    from PIL import Image, ImageFilter
    import io
    os.makedirs(out_dir, exist_ok=True)
    pag = os.path.join(out_dir, "cena.html"); open(pag, "w").write(montar(cfg))
    dur = cfg.get("dur", 15.0); n = int(dur * FPS)
    foco = cfg.get("foco_desfoque", [[0, 0.25], [4, 0.6], [7.5, 1.0], [11, 1.0], [dur, 0.45]])
    tempos = rapido if rapido is not None else [i / FPS for i in range(n)]
    mudo = os.path.join(out_dir, "mudo.mp4"); ff = None
    if rapido is None:
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-framerate", str(FPS),
                               "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", mudo], stdin=subprocess.PIPE)
    quadros = []
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--allow-file-access-from-files"])
        plate = None
        if cfg.get("cenario"):
            arq = os.path.join(AQUI, "assets", "ambiente", "cenarios", cfg["cenario"] + ".mp4")
            ini = cfg.get("cenario_inicio", 0)
            plate = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(ini), "-i", arq, "-vf", f"fps={FPS},scale={W}:{H}",
                                      "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
            ultimo = None; pos_plate = 0
        pf = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=0.4)
        po = b.new_page(viewport={"width": W, "height": H})
        for pg, modo in ((pf, "fundo"), (po, "objeto")):
            pg.goto("file://" + pag + "?modo=" + modo); pg.wait_for_function("window.pronto === true")
        pf.wait_for_timeout(700); po.wait_for_timeout(300)
        for t in tempos:
            po.evaluate(f"setT({t})")
            if plate:
                alvo = int(round(t * FPS))
                while pos_plate <= alvo:
                    buf = plate.stdout.read(W * H * 3)
                    if len(buf) == W * H * 3: ultimo = buf
                    pos_plate += 1
                fundo = Image.frombytes("RGB", (W, H), ultimo)
                r = 0.3 + 7 * _chave(foco, t)
            else:
                pf.evaluate(f"setT({t})")
                fundo = Image.open(io.BytesIO(pf.screenshot(type="jpeg", quality=90))).convert("RGB").resize((W, H), Image.BILINEAR)
                r = 1.2 + 13 * _chave(foco, t)
            fundo = fundo.filter(ImageFilter.GaussianBlur(r))
            obj = Image.open(io.BytesIO(po.screenshot(type="png", omit_background=True))).convert("RGBA")
            fundo.paste(obj, (0, 0), obj)
            if ff: ff.stdin.write(fundo.tobytes())
            else: quadros.append(fundo)
        b.close()
    if plate: plate.kill()
    if ff: ff.stdin.close(); ff.wait()
    return (mudo, dur) if rapido is None else quadros

def main():
    cfg = json.load(open(sys.argv[1])); cid = cfg["id"]
    out = os.path.join(AQUI, "saida", cid); final = os.path.join(out, cid + ".mp4")
    mudo, dur = renderizar(cfg, out)
    t0 = cfg.get("hud", {}).get("t0", 1.6)
    audio = os.path.join(out, "audio.wav")
    video.mixar(dur, None, [], pops=[t0 + 2.6], whooshes=[0.2, dur - 3.4], dings=[dur - 3.2], out=audio)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mudo, "-i", audio, "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-shortest", "-movflags", "+faststart", final], check=True)
    video.quadros(final, [0.5, 3, 6, 8.5, 11, dur - 1], os.path.join(out, "quadros.png"))
    print("Reel em cena:", final)

if __name__ == "__main__":
    main()
