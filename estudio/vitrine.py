"""Estilo "vitrine" (D): o padrão das peças de referência do Guilherme (dez/2026).

Título grande em verde-escuro, celular com a tela do app inclinado, cartões flutuantes com fotos
reais das etiquetas, selos verdes e verde-limão, faíscas limão e o logo colorido sobre fundo claro.
Usado por estudio/carrossel.py quando o JSON tem "estilo": "vitrine". Veja estudio/LEIAME.md.
"""
import html, re

# ---------------- paleta e ícones ----------------
VD = "#0B5D3B"      # verde-escuro dos títulos
VF = "#17834F"      # verde-folha (botões, fundo verde)
LI = "#CDF564"      # verde-limão (destaques, selos, CTA)
CZ = "#F5F6F2"      # fundo claro

def md(t):
    t = html.escape(t or "")
    t = re.sub(r"\*\*(.+?)\*\*", r'<em>\1</em>', t)          # destaque (verde-folha no claro, limão no verde)
    t = re.sub(r"R\$ (?=\d)", "R$&nbsp;", t)
    return t.replace("\n", "<br>")

_P = {  # traços no estilo dos ícones do app (lucide)
    "busca": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>',
    "brilho": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/>',
    "pessoas": '<circle cx="9" cy="8" r="3.5"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 4.5a3.5 3.5 0 010 7M18 14c2 .8 3.5 3 3.5 6"/>',
    "sino": '<path d="M6 16V11a6 6 0 0112 0v5l2 2H4z"/><path d="M10 21h4"/>',
    "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
    "casa": '<path d="M4 11l8-7 8 7v9H4z"/><path d="M10 20v-6h4v6"/>',
    "lista": '<path d="M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01"/>',
    "msg": '<path d="M20 12a8 8 0 01-11.6 7.1L4 20l1-4.2A8 8 0 1120 12z"/>',
    "perfil": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-8 8-8s8 3.6 8 8"/>',
    "carrinho": '<path d="M3 4h2.5l2.2 11h10.6L21 7H6.5"/><circle cx="9" cy="19.5" r="1.4"/><circle cx="17" cy="19.5" r="1.4"/>',
    "pino": '<path d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0113 0c0 5-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
    "seta": '<path d="M9 6l6 6-6 6"/>',
    "relogio": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    "mais": '<path d="M12 5v14M5 12h14"/>',
    "baixo": '<path d="M12 4v15M6 13l6 6 6-6"/>',
    "cima": '<path d="M12 20V5M6 11l6-6 6 6"/>',
    "camera": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
}
def ico(nome, tam=24, cor="currentColor", esp=2.2):
    return (f'<svg width="{tam}" height="{tam}" viewBox="0 0 24 24" fill="none" stroke="{cor}" stroke-width="{esp}" '
            f'stroke-linecap="round" stroke-linejoin="round">{_P[nome]}</svg>')

def faiscas(x, y, giro=0, cor=LI, tam=1.0):
    """Três traços de 'brilho' como nas referências."""
    return (f'<div class="faisca" style="left:{x}px;top:{y}px;transform:rotate({giro}deg) scale({tam})">'
            f'<i style="background:{cor}"></i><i style="background:{cor}"></i><i style="background:{cor}"></i></div>')

# ---------------- tela do app dentro do celular ----------------
def _cabecalho(img):
    icones = "".join(ico(n, 21, "#212121" if n != "brilho" else VF) for n in ["busca", "brilho", "pessoas", "sino", "menu"])
    return (f'<div class="st"><span>9:41</span><span class="bat"></span></div>'
            f'<div class="cab"><img src="{img("logos/02-horizontal-colorida.png")}"><div class="ics">{icones}</div></div>')

def _nav():
    itens = [("casa", "Feed", False), ("lista", "Listas", True), ("mais", "", None), ("msg", "Mensagens", False), ("perfil", "Perfil", False)]
    out = []
    for ic, nome, ativo in itens:
        if ativo is None:
            out.append(f'<div class="nv centro">{ico("mais", 30, "#fff", 2.6)}</div>')
        else:
            cor = "#4F8B5A" if ativo else "#666"
            out.append(f'<div class="nv" style="color:{cor}">{ico(ic, 22, cor)}<span>{nome}</span></div>')
    return f'<div class="nav">{"".join(out)}</div>'

def tela(t, img):
    """t = {"tipo": "listas"|"itens"|"comparar"|"alerta", ...}. Sempre com dados reais (ou rótulos genéricos)."""
    tipo = t.get("tipo", "listas")
    if tipo == "listas":
        cores = ["#4F8B5A", "#1084B2", "#E7A93A", "#EF4343"]
        cards = "".join(
            f'<div class="lcard"><div class="lic" style="background:{cores[k % 4]}">{ico("carrinho", 22, "#fff")}</div>'
            f'<div class="lt"><b>{html.escape(l["nome"])}</b><span>{l.get("itens", "")} itens · {ico("relogio", 13, "#777")} '
            f'{html.escape(l.get("quando", ""))}</span></div>{ico("seta", 18, "#999")}</div>'
            for k, l in enumerate(t.get("listas", [{"nome": "Compras do mês", "itens": 12, "quando": "hoje"}])))
        corpo = (f'<div class="tt"><div><h4>Minhas Listas</h4><p>Organize suas compras</p></div>'
                 f'<span class="btn">{ico("mais", 15, "#fff", 2.8)} Nova Lista</span></div>'
                 f'<div class="onde">{ico("pino", 16, VF)} <b>Onde Comprar?</b><span>Comparar preços {ico("seta", 13, "#777")}</span></div>'
                 f'{cards}')
    elif tipo == "comparar":
        linhas = []
        for k, m in enumerate(t["mercados"]):
            melhor = k == 0
            linhas.append(f'<div class="mrow{" melhor" if melhor else ""}"><div><b>{html.escape(m["nome"])}</b>'
                          f'<span>{html.escape(m.get("nota", ""))}</span></div><strong>{md(m["preco"])}</strong></div>')
        corpo = (f'<div class="tt"><div><h4>Onde comprar</h4><p>{html.escape(t.get("produto", ""))}</p></div></div>'
                 f'<div class="selinho">{ico("check", 14, "#fff", 3)} mais barato primeiro</div>{"".join(linhas)}')
    elif tipo == "itens":
        its = "".join(
            f'<div class="lcard"><div class="nic">{ico("check", 18, VD, 3)}</div><div class="lt"><b>{html.escape(i["nome"])}</b>'
            f'<span>{md(i.get("nota", ""))}</span></div></div>' for i in t["itens"])
        corpo = (f'<div class="tt"><div><h4>{html.escape(t.get("lista", "Minha lista"))}</h4><p>{len(t["itens"])} itens</p></div>'
                 f'<span class="btn">{ico("mais", 15, "#fff", 2.8)} Item</span></div>{its}')
    elif tipo == "alerta":
        ns = "".join(
            f'<div class="ncard"><div class="nic">{ico(a.get("icone", "baixo"), 18, VD, 2.8)}</div><div class="lt"><b>{md(a["titulo"])}</b>'
            f'<span>{md(a.get("texto", ""))}</span></div></div>' for a in t["alertas"])
        corpo = (f'<div class="tt"><div><h4>Notificações</h4><p>Alertas de preço</p></div></div>{ns}')
    else:
        raise SystemExit(f"tela desconhecida: {tipo}")
    return f'<div class="tela">{_cabecalho(img)}<div class="corpo">{corpo}</div>{_nav()}</div>'

def celular(t, img, x, y, giro=-5, larg=440):
    return (f'<div class="cel" style="left:{x}px;top:{y}px;width:{larg}px;transform:rotate({giro}deg)">'
            f'<div class="ilha"></div>{tela(t, img)}</div>')

# ---------------- peças ----------------
def cartao(c, img, x, y, larg=300, alt=300, giro=0):
    """Cartão branco com foto real da etiqueta, legenda com preço e selo limão (seta)."""
    foto = img("fotos-app/" + c["foto"]) if "/" not in c["foto"] else img(c["foto"])
    selo = ""
    if c.get("seta"):
        selo = f'<div class="bolha {c["seta"]}">{ico("baixo" if c["seta"] == "baixo" else "cima", 34, VD if c["seta"] == "baixo" else "#fff", 3)}</div>'
    leg = ""
    if c.get("rotulo") or c.get("preco"):
        leg = (f'<div class="leg"><span>{md(c.get("rotulo", ""))}</span>'
               f'{"<b>" + md(c["preco"]) + "</b>" if c.get("preco") else ""}'
               f'{"<small>" + md(c["nota"]) + "</small>" if c.get("nota") else ""}</div>')
    return (f'<div class="cartao" style="left:{x}px;top:{y}px;width:{larg}px;transform:rotate({giro}deg)">'
            f'<div class="ft" style="height:{alt}px;background-image:url(\'{foto}\');background-position:{c.get("foco", "center")}"></div>'
            f'{leg}{selo}</div>')

def selo(s, x, y, giro=-6, verde=True):
    cls = "selo" + ("" if verde else " limao")
    return (f'<div class="{cls}" style="left:{x}px;top:{y}px;transform:rotate({giro}deg)">'
            f'<span>{md(s["texto"])}</span>{ico(s.get("icone", "carrinho"), 64, "#fff" if verde else VD, 2.4)}</div>')

def logo(img, x=60, y=1222, pilula=False):
    return (f'<div class="logo{" pil" if pilula else ""}" style="left:{x}px;top:{y}px">'
            f'<img src="{img("logos/02-horizontal-colorida.png")}"></div>')

def rodape(s, escuro=False):
    if not s.get("fonte"): return ""
    return f'<div class="fonte{" esc" if escuro else ""}">{md(s["fonte"])}</div>'

def slide(s, i, n, g, img):
    tipo = s["tipo"]; fundo = ""
    if tipo == "lista":          # ref. 1 e 3: título à esquerda, foto real embaixo, celular à direita
        f = img("fotos-app/" + s["fundo"]) if s.get("fundo") else ""
        fundo = f'<div class="ffoto deco" style="background-image:url(\'{f}\')"></div><div class="onda deco"></div>' if f else ""
        cs = s.get("cartoes", [])
        el = (f'<div class="txt" style="left:64px;top:70px;width:960px"><h1>{md(s["titulo"])}</h1><p>{md(s.get("sub", ""))}</p></div>'
              + faiscas(930, 330, 35, tam=0.8)
              + celular(s["tela"], img, 620, 470, 5, 340)
              + (cartao(cs[0], img, 50, 540, 340, 260, -4) if len(cs) > 0 else "")
              + (cartao(cs[1], img, 330, 900, 250, 140, 4) if len(cs) > 1 else "")
              + logo(img, 52, 1236))
        cls = "claro"
    elif tipo == "selos":        # ref. 2: título central, celular no meio, selos dos lados
        cs = s.get("cartoes", []); ss = s.get("selos", [])
        el = (f'<div class="txt centro" style="left:40px;top:60px;width:1000px"><h1>{md(s["titulo"])}</h1><p>{md(s.get("sub", ""))}</p></div>'
              + celular(s["tela"], img, 340, 350, 7, 400)
              + (selo(ss[0], 70, 470, -6) if len(ss) > 0 else "")
              + (selo(ss[1], 775, 690, 5, False) if len(ss) > 1 else "")
              + faiscas(70, 400, -40) + faiscas(850, 620, 30)
              + (cartao(cs[0], img, 40, 830, 300, 250, -3) if cs else "")
              + logo(img, 52, 1236))
        cls = "claro"
    elif tipo == "verde":        # ref. 4: fundo verde, título branco, subtítulo limão
        cs = s.get("cartoes", [])
        el = (f'<div class="txt" style="left:64px;top:70px;width:960px"><h1>{md(s["titulo"])}</h1><p>{md(s.get("sub", ""))}</p></div>'
              + celular(s["tela"], img, 90, 455, -6, 340)
              + (cartao(cs[0], img, 520, 470, 460, 440, 3) if len(cs) > 0 else "")
              + (cartao(cs[1], img, 600, 980, 330, 140, -3) if len(cs) > 1 else "")
              + faiscas(900, 1000, 30, tam=0.8)
              + logo(img, 52, 1220, True))
        cls = "verde"
    elif tipo == "comparar":     # ref. 5: prateleira com duas etiquetas reais em cima, texto e CTA embaixo
        a, b = s["etiquetas"]
        def et(e, x):
            foto = img("fotos-app/" + e["foto"])
            return (f'<div class="prat" style="left:{x}px;background-image:url(\'{foto}\');background-position:{e.get("foco", "center")}"></div>'
                    f'<div class="etq" style="left:{x + 40}px;top:{e.get("y", 470 if x == 0 else 330)}px"><small>{html.escape(e["mercado"])}</small><b>{md(e["preco"])}</b>'
                    f'<i>{html.escape(e.get("nota", ""))}</i></div>')
        el = (et(a, 0) + et(b, 540) + '<div class="metade"></div>'
              + f'<div class="txt" style="left:60px;top:735px;width:610px"><h1 class="m">{md(s["titulo"])}</h1><p class="p">{md(s.get("sub", ""))}</p></div>'
              + f'<div class="cta" style="left:60px;top:1080px">{md(s.get("cta", "Compare no app"))}</div>'
              + celular(s["tela"], img, 690, 545, 6, 350)
              + logo(img, 52, 1236))
        cls = "claro"
    elif tipo == "alerta":       # ref. 6: título central com faíscas, celular com alertas, selos de sino
        cs = s.get("cartoes", [])
        el = (f'<div class="txt centro" style="left:40px;top:60px;width:1000px"><h1>{md(s["titulo"])}</h1><p>{md(s.get("sub", ""))}</p></div>'
              + faiscas(50, 80, -30) + faiscas(910, 80, 30)
              + celular(s["tela"], img, 340, 360, -4, 400)
              + f'<div class="sino" style="left:800px;top:520px">{ico("sino", 70, VD, 2.6)}</div>'
              + f'<div class="sino p" style="left:850px;top:720px">{ico("sino", 46, VD, 2.6)}</div>'
              + (cartao(cs[0], img, 40, 560, 300, 280, -4) if len(cs) > 0 else "")
              + (cartao(cs[1], img, 770, 900, 270, 200, 4) if len(cs) > 1 else "")
              + logo(img, 52, 1236))
        cls = "claro"
    elif tipo == "cartoes":      # página interna: título e 2 cartões com fotos e preços
        cs = s["cartoes"]
        el = (f'<div class="txt" style="left:64px;top:70px;width:960px"><h1 class="m">{md(s["titulo"])}</h1><p>{md(s.get("sub", ""))}</p></div>'
              + cartao(cs[0], img, 60, 400, 460, 560, -3)
              + (cartao(cs[1], img, 560, 440, 460, 560, 3) if len(cs) > 1 else "")
              + faiscas(880, 290, 30)
              + logo(img, 52, 1236))
        cls = "claro"
    elif tipo == "cta":          # última página: fundo verde, chamada e logo na pílula branca
        el = (f'<div class="txt centro" style="left:60px;top:380px;width:960px"><h1>{md(s["titulo"])}</h1><p>{md(s.get("sub", ""))}</p></div>'
              + f'<div class="cta grande" style="left:290px;top:860px">{md(s.get("cta", "localprice.com.br"))}</div>'
              + faiscas(160, 300, -35) + faiscas(860, 300, 35)
              + logo(img, 330, 1100, True))
        cls = "verde"
    else:
        raise SystemExit(f"tipo de página desconhecido no estilo vitrine: {tipo}")
    pag = f'<div class="pag">{i}/{n}</div>' if n > 1 else ""
    return f'<section class="post vit {cls}">{fundo}{el}{rodape(s, cls == "verde")}{pag}</section>'

CSS = """
@font-face { font-family: "Figtree"; font-weight: 300 900; src: url("FONTES/Figtree-var.ttf"); }
@font-face { font-family: "Inter"; font-weight: 100 900; src: url("FONTES/Inter-var.ttf"); }
.post.vit { display: block; font-family: Figtree, sans-serif; }
.post.vit > * { position: absolute; }
.claro { background: linear-gradient(180deg, #FFFFFF 0%, CZ 100%); }
.verde { background: radial-gradient(120% 90% at 70% 30%, #1B8C55 0%, VF 45%, #0D5E3A 100%); }
.txt h1 { font: 800 88px/1.0 Figtree; letter-spacing: -3px; color: VD; }
.txt h1.m { font-size: 72px; letter-spacing: -2px; line-height: 1.02; }
.txt p.p { font-size: 34px; margin-top: 14px; }
.txt p { font: 500 38px/1.2 Figtree; color: #12663F; margin-top: 18px; letter-spacing: -0.5px; }
.txt em { font-style: normal; color: VF; } .txt p em { font-weight: 800; }
.verde .txt h1 { color: #fff; } .verde .txt p { color: LI; } .verde .txt em { color: LI; }
.txt.centro { text-align: center; }
.faisca { width: 120px; height: 120px; }
.faisca i { position: absolute; width: 16px; height: 62px; border-radius: 10px; left: 52px; top: 0; transform-origin: 8px 110px; }
.faisca i:nth-child(1) { transform: rotate(-42deg); } .faisca i:nth-child(3) { transform: rotate(42deg); }
.ffoto { left: 0; top: 520px; width: 1080px; height: 830px; background-size: cover; background-position: center;
  filter: blur(22px) saturate(.9) brightness(1.12); transform: scale(1.1); opacity: .75; }
.onda { left: -60px; top: 440px; width: 1200px; height: 190px; background: #fff; border-radius: 0 0 50% 50% / 0 0 100% 100%; transform: rotate(-3deg); }
.claro .ffoto ~ .logo { background: #fff; border-radius: 26px; padding: 10px 18px; left: 40px !important; top: 1214px !important; box-shadow: 0 6px 20px rgba(0,0,0,.12); }
/* celular */
.cel { border-radius: 64px; background: #18181a; padding: 13px; box-shadow: 0 40px 80px rgba(0,0,0,.28), inset 0 0 0 3px #3a3a3e; z-index: 3; }
.cel .ilha { position: absolute; top: 26px; left: 50%; margin-left: -62px; width: 124px; height: 34px; background: #000; border-radius: 20px; z-index: 2; }
.tela { background: #FAFAFA; border-radius: 52px; overflow: hidden; height: 100%; display: flex; flex-direction: column; font-family: Inter; color: #212121; aspect-ratio: 9 / 19.2; }
.st { display: flex; justify-content: space-between; padding: 22px 34px 4px; font: 700 17px Inter; height: 54px; }
.st .bat { width: 28px; height: 13px; border: 2px solid #212121; border-radius: 4px; margin-top: 3px; }
.cab { display: flex; align-items: center; justify-content: space-between; padding: 14px 18px 12px; background: #fff; border-bottom: 1px solid #eee; }
.cab img { height: 34px; } .cab .ics { display: flex; gap: 9px; }
.corpo { flex: 1; padding: 18px 16px 0; overflow: hidden; }
.tt { display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px; }
.tt h4 { font: 800 22px Nunito; letter-spacing: -0.3px; white-space: nowrap; } .tt p { font: 400 14px Inter; color: #777; margin-top: 2px; }
.btn { background: linear-gradient(135deg, #5D9A68, #3F7149); color: #fff; font: 600 13.5px Inter; border-radius: 11px; padding: 9px 10px; display: flex; gap: 5px; align-items: center; white-space: nowrap; }
.onde { display: flex; align-items: center; gap: 7px; background: #F1F3EF; border: 1px solid #E3E6E0; border-radius: 14px; padding: 13px 12px; font: 13.5px Inter; margin-bottom: 14px; }
.onde b { font-weight: 600; } .onde span { margin-left: auto; color: #666; display: flex; align-items: center; gap: 3px; font-size: 12.5px; }
.lcard, .ncard { display: flex; align-items: center; gap: 12px; background: #fff; border: 1px solid #ECECEC; border-radius: 16px; padding: 14px 12px; margin-bottom: 10px; }
.lic { width: 46px; height: 46px; border-radius: 12px; display: grid; place-items: center; flex: none; }
.lt { flex: 1; min-width: 0; } .lt b { display: block; font: 600 16px Inter; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.lt span { display: flex; align-items: center; gap: 4px; font: 13px Inter; color: #777; margin-top: 3px; }
.ncard .lt span { display: block; } .nic { width: 40px; height: 40px; border-radius: 50%; background: LI; display: grid; place-items: center; flex: none; }
.selinho { display: inline-flex; gap: 5px; align-items: center; background: #4F8B5A; color: #fff; font: 600 12px Inter; border-radius: 20px; padding: 5px 10px; margin-bottom: 10px; }
.mrow { display: flex; justify-content: space-between; align-items: center; background: #fff; border: 1px solid #ECECEC; border-radius: 14px; padding: 13px 13px; margin-bottom: 9px; }
.mrow b { display: block; font: 600 15px Inter; } .mrow span { font: 12px Inter; color: #777; }
.mrow strong { font: 800 21px Nunito; white-space: nowrap; } .mrow.melhor { border: 2px solid #4F8B5A; background: #F2F8F1; } .mrow.melhor strong { color: #3F7149; }
.nav { display: flex; justify-content: space-around; align-items: center; background: #fff; border-top: 1px solid #eee; padding: 10px 6px 26px; }
.nv { display: flex; flex-direction: column; align-items: center; gap: 3px; font: 11px Inter; }
.nv.centro { width: 58px; height: 58px; border-radius: 50%; background: linear-gradient(135deg, #5D9A68, #3F7149); justify-content: center; margin-top: -26px; box-shadow: 0 6px 14px rgba(63,113,73,.4); }
/* cartões, selos, CTA, logo */
.cartao { background: #fff; border-radius: 34px; padding: 14px; box-shadow: 0 22px 50px rgba(0,0,0,.18); z-index: 4; }
.cartao .ft { border-radius: 24px; background-size: cover; }
.cartao .leg { padding: 12px 8px 4px; } .cartao .leg span { display: block; font: 700 23px/1.15 Figtree; color: #222; }
.cartao .leg b { display: block; font: 800 42px/1.05 Figtree; color: VD; letter-spacing: -1.5px; white-space: nowrap; }
.cartao .leg small { display: block; font: 500 18px/1.2 Figtree; color: #666; margin-top: 2px; }
.bolha { position: absolute; top: -22px; right: -22px; width: 76px; height: 76px; border-radius: 50%; background: LI; display: grid; place-items: center; box-shadow: 0 8px 18px rgba(0,0,0,.18); }
.bolha.cima { background: #EF4343; }
.selo { width: 270px; height: 250px; border-radius: 44px; background: linear-gradient(145deg, #1E9A5E, VD); color: #fff; padding: 34px 30px; z-index: 4;
  box-shadow: 0 24px 44px rgba(11,93,59,.35); display: flex; flex-direction: column; justify-content: space-between; }
.selo span { font: 700 40px/1.05 Figtree; letter-spacing: -1px; }
.selo.limao { background: LI; color: VD; box-shadow: 0 24px 44px rgba(120,160,20,.35); }
.sino { width: 130px; height: 120px; border-radius: 34px; background: LI; display: grid; place-items: center; z-index: 4; box-shadow: 0 14px 30px rgba(120,160,20,.35); }
.sino.p { width: 90px; height: 84px; border-radius: 26px; }
.cta { background: LI; color: VD; font: 800 44px Figtree; border-radius: 26px; padding: 26px 54px; letter-spacing: -1px; white-space: nowrap; }
.cta.grande { font-size: 50px; padding: 30px 60px; }
.logo img { height: 92px; display: block; }
.logo.pil { background: #fff; border-radius: 30px; padding: 14px 26px; box-shadow: 0 10px 30px rgba(0,0,0,.2); }
.prat { top: 0; width: 540px; height: 700px; background-size: cover; }
.etq { top: 470px; background: #fff; border-radius: 10px; padding: 14px 22px 12px; width: 420px; box-shadow: 0 10px 26px rgba(0,0,0,.3); z-index: 2; }
.etq small { display: block; font: 600 26px Inter; color: #333; } .etq b { display: block; font: 800 66px/1.05 Figtree; color: #212121; letter-spacing: -2px; white-space: nowrap; }
.etq i { display: block; font: normal 500 20px Inter; color: #666; }
.metade { left: 0; top: 700px; width: 1080px; height: 650px; background: CZ; }
.fonte { right: 40px; bottom: 26px; max-width: 560px; text-align: left; font: 500 16px/1.3 Inter; color: #444; z-index: 6; background: rgba(255,255,255,.88); border-radius: 14px; padding: 8px 14px; }
.fonte.esc { color: #fff; background: rgba(0,0,0,.22); }

.vit .pag { left: auto; right: 46px; top: 40px; bottom: auto; font: 700 24px Inter; color: #9a9a9a; }
""".replace("VD", VD).replace("VF", VF).replace("LI", LI).replace("CZ", CZ)
