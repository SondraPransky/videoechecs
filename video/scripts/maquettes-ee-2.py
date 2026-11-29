# Trois nouvelles pistes graphiques (maquettes) : Feuille de partie, Affiche jaune, Carte de membre
# Usage : python3 scripts/maquettes-ee-2.py <dossier de sortie>  (crée <dossier>/pistes2/maquettes/)
import sys, re, shutil, pathlib
V = pathlib.Path("/home/user/videoechecs/video"); S = pathlib.Path(sys.argv[1]); OUTM = S / "pistes2" / "maquettes"
src = V / "scripts/emails.py"; g = {"__file__": str(src), "__name__": "maquette"}
sys.argv = ["emails.py", "ee"]; exec(compile(src.read_text(), str(src), "exec"), g)
if OUTM.exists(): shutil.rmtree(OUTM)
shutil.copytree(V / "build/_emails-ee_apercu/img", OUTM / "img")
E = {e["id"]: e for e in g["E"]}; C = g["C"]; SANS = g["SANS"]
NUIT, JAUNE, TEXTE = C["nuit"], C["jaune"], C["texte"]
LOGO_BANDE = f'<tr><td class="m-pad" style="background:{NUIT};padding:14px 32px"><img src="{{IMG}}/logo-blanc.png" width="104" alt="Europe Échecs" style="display:block;border:0;width:104px;height:auto"></td></tr>'

def extraire_titre(h):   # surtitre et titre, posés dans le corps quand TITRE_SUR_NUIT est faux
    m = re.search(r'(<div style="font-family:[^"]*margin:0 0 14px">&mdash;&nbsp;(.*?)</div>)(<h1 style="[^"]*">(.*?)</h1>)', h, re.S)
    return m, (m.group(2) if m else ""), (m.group(4) if m else "")

# ---------- 1. Feuille de partie ----------
def retouche_feuille(h):
    m, sur, titre = extraire_titre(h)
    if m:
        titre = re.sub(r'color:#[0-9a-fA-F]{6}">', f'color:{NUIT};font-weight:400">', titre)
        cases = (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border:2px solid {NUIT};margin:0 0 24px">'
                 f'<tr><td style="padding:6px 12px;border-bottom:1px solid {NUIT};font:800 11px/1.4 {SANS};letter-spacing:.2em;text-transform:uppercase;color:{NUIT}">Feuille de partie · {sur}</td></tr>'
                 f'<tr><td style="padding:14px 12px 16px;font:700 26px/1.2 {SANS};color:{TEXTE}">{titre}</td></tr></table>')
        h = h.replace(m.group(0), cases, 1)
    h = h.replace(f'background:{C["fond"]};border-radius:12px', f'background:#ffffff;border:1px solid {NUIT};border-radius:0')
    h = h.replace("border-radius:12px;margin:0 0 22px", "border-radius:0;margin:0 0 22px").replace("border:1px solid #e4e1d8;border-radius:12px", f"border:1px solid {NUIT};border-radius:0")
    return h
C_FEUILLE = dict(C, carte="#fffdf6")

# ---------- 2. Affiche jaune ----------
def retouche_affiche(h, piece=None):
    m, sur, titre = extraire_titre(h)
    if m:
        h = h.replace(m.group(0), "", 1)
        titre = re.sub(r'color:#[0-9a-fA-F]{6}">', f'color:{NUIT};font-weight:400">', titre)
        txt = (f'<div style="font:800 12px/1.4 {SANS};letter-spacing:.18em;text-transform:uppercase;color:{NUIT};margin:0 0 12px">{sur}</div>'
               f'<div style="font:800 36px/1.08 {SANS};letter-spacing:-.01em;color:{NUIT}">{titre}</div>')
        img = f'<td width="96" valign="bottom" align="right" style="padding:0 0 0 12px"><img src="{{IMG}}/piece-{piece}-jaune.png" width="90" alt="" style="display:block;width:90px;height:auto;border:0"></td>' if piece else ""
        bande = (f'<tr><td class="m-pad" style="background:{JAUNE};padding:30px 32px 32px"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr><td valign="bottom">{txt}</td>{img}</tr></table></td></tr>'
                 f'<tr><td height="6" style="height:6px;background:{NUIT};font-size:0;line-height:0">&nbsp;</td></tr>')
        h = h.replace("<!--BANDEAU-->", bande, 1)
    return h

# ---------- 3. Carte de membre ----------
def carte_membre(ligne2, ligne3):
    return (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="max-width:420px;margin:0 auto 26px;border-radius:18px;background:{NUIT};background-image:linear-gradient(135deg,{NUIT} 0%,#0b3a5c 100%)">'
            f'<tr><td style="padding:20px 22px 6px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            f'<td><img src="{{IMG}}/logo-blanc.png" width="92" alt="Europe Échecs" style="display:block;width:92px;height:auto;border:0"></td>'
            f'<td align="right" style="font:800 10px/1.3 {SANS};letter-spacing:.22em;text-transform:uppercase;color:{JAUNE}">Carte de membre</td></tr></table></td></tr>'
            f'<tr><td style="padding:22px 22px 4px;font:700 24px/1.2 {SANS};color:#ffffff">[PSEUDO]</td></tr>'
            f'<tr><td style="padding:0 22px 2px;font:600 15px/1.5 {SANS};color:{JAUNE}">{ligne2}</td></tr>'
            f'<tr><td style="padding:0 22px 20px;font:14px/1.5 {SANS};color:#c9d7e5">{ligne3}</td></tr>'
            f'<tr><td height="8" style="height:8px;font-size:0;line-height:0;background:{JAUNE};border-radius:0 0 18px 18px">&nbsp;</td></tr></table>')
CARTES = {"07-bienvenue-abonnement": ("Abonné Europe Échecs", "Bienvenue parmi nos membres"),
          "10-abonnement-echeance": ("[PACK]", "Valable jusqu'au [DATE_FIN]"),
          "20-recu-renouvellement": ("[SERVICE]", "Prochain prélèvement le [DATE_PROCHAIN_PAIEMENT]"),
          "48-anniversaire-abonnement": ("Membre depuis un an", "[SERVICE]")}
def retouche_carte(eid):
    def f(h):
        a = '<tr><td class="m-pad" style="padding:34px 32px 30px">\n'
        return h.replace(a, a + carte_membre(*CARTES[eid]), 1) if a in h else h
    return f

# silhouettes marine sur fond transparent, pour le fond jaune de l'affiche
from PIL import Image as _I
for _p in "KQRN":
    _im = _I.open(V.parent / f"assets/brand/europe-echecs/email/piece-{_p}.png").convert("RGB"); _bg = _im.getpixel((2, 2))
    _a = _im.point(lambda v: 0).convert("L"); _px = _im.load(); _ap = _a.load()
    for _y in range(_im.height):
        for _x in range(_im.width):
            _d = sum(abs(a - b) for a, b in zip(_px[_x, _y], _bg)); _ap[_x, _y] = min(255, _d * 4)
    _out = _I.new("RGBA", _im.size, (2, 38, 61, 0)); _out.putalpha(_a); _out.save(OUTM / "img" / f"piece-{_p}-jaune.png")
# ---------- rendu ----------
BASE = {k: g[k] for k in ("ENTETE", "TITRE_SUR_NUIT", "DAMIER", "PIED_NUIT", "C")}
def rendre(e, nom, reglages=None, retouche=None):
    e = dict(e); e.pop("gabarit", None) if nom != "actuel" else None
    g.update(BASE); g.update(reglages or {})
    try: h = g["page"](e)
    finally: g.update(BASE)
    if retouche: h = retouche(h)
    h = h[:h.index("<body")] + g["typo"](h[h.index("<body"):])
    h = h.replace("<sup>", '<sup style="font-size:.7em;line-height:0;vertical-align:super">')
    hb = h.replace("{IMG}", "img").replace("{FONTS}", g["FONTS_WEB"])
    (OUTM / f"{nom}-{e['id']}.html").write_text(g["teinte"](g["exemple"](hb, e.get("exemples"))))

FEUILLE = ["81-differe-partie-terminee", "89-tournoi-nouvelle-ronde", "44-votre-mois", "96-tournoi-termine"]
AFFICHE = ["06-offre-de-bienvenue", "24-offre-bienvenue-rappel", "34-promo-boutique", "41-noel-carte-cadeau"]
for i in FEUILLE + AFFICHE + list(CARTES): rendre(E[i], "actuel")
for i in FEUILLE:
    rendre(E[i], "feuille", {"TITRE_SUR_NUIT": False, "DAMIER": False, "PIED_NUIT": False, "C": C_FEUILLE,
                             "ENTETE": LOGO_BANDE + f'<tr><td height="4" style="height:4px;background:{JAUNE};font-size:0;line-height:0">&nbsp;</td></tr>'}, retouche_feuille)
for i in AFFICHE:
    rendre(E[i], "affiche", {"TITRE_SUR_NUIT": False, "DAMIER": False, "ENTETE": LOGO_BANDE + "<!--BANDEAU-->"},
           lambda h, p=g["PIECE_RUBRIQUE"].get(E[i]["cat"]): retouche_affiche(h, p))
for i in CARTES: rendre(E[i], "carte", None, retouche_carte(i))
print(sorted(f.name for f in OUTM.glob("*.html")))
