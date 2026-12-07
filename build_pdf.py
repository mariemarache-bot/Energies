# -*- coding: utf-8 -*-
"""Genere la newsletter ECO de Saint-Just (A4 PDF).

Usage : python3 build_pdf.py
Sortie : newsletter_eco_stjust.pdf
"""

import math
import os

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import Color, HexColor
from reportlab.pdfgen import canvas

WIDTH, HEIGHT = A4

VERT_FONCE = HexColor("#1B5E20")
VERT = HexColor("#2E7D32")
VERT_CLAIR = HexColor("#A5D6A7")
VERT_PALE = HexColor("#E8F5E9")
SOLEIL = HexColor("#F9A825")
SOLEIL_CLAIR = HexColor("#FDD835")
BLEU_CIEL = HexColor("#D6EEFB")
BLEU_PANNEAU = HexColor("#1565C0")
BLEU_PANNEAU_CLAIR = HexColor("#64B5F6")
GRIS_TOIT = HexColor("#8D6E63")
BLANC = HexColor("#FFFFFF")
TEXTE = HexColor("#263238")

NOM_PDF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "newsletter_eco_stjust.pdf")


def celsius_vers_rgb(c):
    return c


def fond_degrade(c, x, y, w, h, haut, bas):
    pas = 4.0
    n = max(1, int(h / pas))
    dh = h / n
    for i in range(n):
        t = i / max(1, n - 1)
        col = Color(
            haut.red + (bas.red - haut.red) * t,
            haut.green + (bas.green - haut.green) * t,
            haut.blue + (bas.blue - haut.blue) * t,
        )
        c.setFillColor(col)
        c.rect(x, y + h - (i + 1) * dh, w, dh + 0.5, stroke=0, fill=1)


def dessiner_soleil(c, cx, cy, r):
    c.saveState()
    c.setFillColor(SOLEIL_CLAIR)
    c.setStrokeColor(SOLEIL)
    c.setLineWidth(2.5)
    for k in range(12):
        a = math.radians(k * 30)
        x1 = cx + math.cos(a) * (r + 5)
        y1 = cy + math.sin(a) * (r + 5)
        x2 = cx + math.cos(a) * (r + 15)
        y2 = cy + math.sin(a) * (r + 15)
        c.line(x1, y1, x2, y2)
    c.setFillColor(SOLEIL)
    c.circle(cx, cy, r, stroke=0, fill=1)
    c.setFillColor(HexColor("#FFF3C4"))
    c.circle(cx - r * 0.25, cy + r * 0.3, r * 0.22, stroke=0, fill=1)
    c.restoreState()


def dessiner_maison_solaire(c, x, sol, largeur, hauteur_mur, hauteur_toit):
    c.saveState()
    c.setFillColor(BLANC)
    c.setStrokeColor(GRIS_TOIT)
    c.setLineWidth(1.5)
    p = c.beginPath()
    p.moveTo(x, sol)
    p.lineTo(x, sol + hauteur_mur)
    p.lineTo(x + largeur / 2, sol + hauteur_mur + hauteur_toit)
    p.lineTo(x + largeur, sol + hauteur_mur)
    p.lineTo(x + largeur, sol)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.setFillColor(HexColor("#5D4037"))
    c.rect(x + largeur * 0.12, sol, largeur * 0.16, hauteur_mur * 0.55, stroke=0, fill=1)
    c.setFillColor(BLEU_CIEL)
    c.setStrokeColor(GRIS_TOIT)
    c.setLineWidth(0.6)
    c.rect(x + largeur * 0.62, sol + hauteur_mur * 0.2, largeur * 0.22, hauteur_mur * 0.35, stroke=1, fill=1)
    pente = hauteur_toit / (largeur / 2)
    panneau = min(14.0, hauteur_toit * 0.5)
    c.setFillColor(BLEU_PANNEAU)
    for k in range(3):
        px = x + largeur * (0.08 + k * 0.30)
        py = sol + hauteur_mur - 2 + pente * (0.08 + k * 0.30) + panneau * 0.12
        c.saveState()
        c.translate(px + largeur * 0.15, py + panneau / 2)
        c.rotate(math.degrees(math.atan(pente)))
        c.setFillColor(BLEU_PANNEAU)
        c.rect(-largeur * 0.15, -panneau / 2, largeur * 0.30, panneau, stroke=0, fill=1)
        c.setStrokeColor(BLEU_PANNEAU_CLAIR)
        c.setLineWidth(0.8)
        for i in range(1, 3):
            c.line(-largeur * 0.15, -panneau / 2 + panneau * i / 3, largeur * 0.15, -panneau / 2 + panneau * i / 3)
        for i in (-1, 0, 1):
            c.line(largeur * 0.15 * i / 2, -panneau / 2, largeur * 0.15 * i / 2, panneau / 2)
        c.restoreState()
    c.restoreState()


def dessiner_coche(c, cx, cy, r, couleur=VERT):
    c.saveState()
    c.setFillColor(couleur)
    c.circle(cx, cy, r, stroke=0, fill=1)
    c.setStrokeColor(BLANC)
    c.setLineWidth(r * 0.28)
    c.setLineCap(1)
    c.line(cx - r * 0.45, cy + r * 0.02, cx - r * 0.1, cy - r * 0.4)
    c.line(cx - r * 0.1, cy - r * 0.4, cx + r * 0.5, cy + r * 0.35)
    c.restoreState()


def dessiner_eclair(c, cx, cy, r, couleur=SOLEIL):
    c.saveState()
    c.setFillColor(couleur)
    c.circle(cx, cy, r, stroke=0, fill=1)
    s = r / 10.0
    p = c.beginPath()
    p.moveTo(cx + 1.5 * s, cy + 4 * s)
    p.lineTo(cx - 3 * s, cy + 0.5 * s)
    p.lineTo(cx - 0.5 * s, cy + 0.5 * s)
    p.lineTo(cx - 1.5 * s, cy - 4 * s)
    p.lineTo(cx + 3 * s, cy - 0.5 * s)
    p.lineTo(cx + 0.5 * s, cy - 0.5 * s)
    p.close()
    c.setFillColor(BLANC)
    c.drawPath(p, stroke=0, fill=1)
    c.restoreState()


def dessiner_personnes(c, cx, cy, r, couleur=VERT):
    c.saveState()
    c.setFillColor(couleur)
    c.circle(cx, cy, r, stroke=0, fill=1)
    c.setFillColor(BLANC)
    c.circle(cx - r * 0.28, cy + r * 0.25, r * 0.16, stroke=0, fill=1)
    c.circle(cx + r * 0.28, cy + r * 0.25, r * 0.16, stroke=0, fill=1)
    p = c.beginPath()
    p.moveTo(cx - r * 0.55, cy - r * 0.35)
    p.curveTo(cx - r * 0.55, cy + r * 0.02, cx - r * 0.05, cy + r * 0.02, cx - r * 0.05, cy - r * 0.35)
    p.close()
    p.moveTo(cx + r * 0.05, cy - r * 0.35)
    p.curveTo(cx + r * 0.05, cy + r * 0.02, cx + r * 0.55, cy + r * 0.02, cx + r * 0.55, cy - r * 0.35)
    p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.restoreState()


def encadre(c, x, y, w, h, titre, lignes, icone, couleur_icone):
    c.saveState()
    c.setFillColor(VERT_PALE)
    c.setStrokeColor(VERT_CLAIR)
    c.setLineWidth(1)
    c.roundRect(x, y, w, h, 10, stroke=1, fill=1)
    icone(c, x + 21, y + h - 21, 12, couleur_icone)
    c.setFillColor(VERT_FONCE)
    c.setFont("Helvetica-Bold", 11.5)
    c.drawString(x + 40, y + h - 25, titre)
    c.setFillColor(TEXTE)
    c.setFont("Helvetica", 9.5)
    ty = y + h - 44
    for ligne in lignes:
        c.drawString(x + 14, ty, ligne)
        ty -= 13
    c.restoreState()


def pastille(c, cx, cy, r, haut, bas):
    c.saveState()
    c.setFillColor(BLANC)
    c.setStrokeColor(couleur_bord(haut))
    c.setLineWidth(1.5)
    c.circle(cx, cy, r, stroke=1, fill=1)
    c.setFillColor(VERT_FONCE)
    c.setFont("Helvetica-Bold", 17)
    c.drawCentredString(cx, cy + 3, haut)
    c.setFont("Helvetica", 8)
    c.drawCentredString(cx, cy - 14, bas)
    c.restoreState()


def couleur_bord(h):
    return VERT_CLAIR


def generer():
    c = canvas.Canvas(NOM_PDF, pagesize=A4)
    c.setTitle("Newsletter ECO - Saint-Just")
    c.setAuthor("Energies du Canut a l'Oust")

    marge = 36
    largeur_utile = WIDTH - 2 * marge

    fond_degrade(c, 0, 0, WIDTH, HEIGHT, BLANC, VERT_PALE)

    # ----- Bandeau d'en-tete -----
    hauteur_bandeau = 96
    fond_degrade(c, 0, HEIGHT - hauteur_bandeau, WIDTH, hauteur_bandeau, VERT, VERT_FONCE)
    dessiner_soleil(c, WIDTH - 70, HEIGHT - hauteur_bandeau / 2, 26)
    c.setFillColor(BLANC)
    c.setFont("Helvetica-Bold", 24)
    c.drawString(marge, HEIGHT - 48, "Énergies du Canut à l'Oust")
    c.setFont("Helvetica", 13)
    c.drawString(marge, HEIGHT - 68, "Le solaire citoyen du territoire — Maîtrisons notre énergie !")
    c.setFont("Helvetica-Bold", 11)
    c.setFillColor(SOLEIL_CLAIR)
    c.drawString(marge, HEIGHT - 86, "NEWSLETTER — SAINT-JUST")

    # ----- Titre -----
    y = HEIGHT - hauteur_bandeau - 52
    c.setFillColor(VERT_FONCE)
    c.setFont("Helvetica-Bold", 27)
    c.drawCentredString(WIDTH / 2, y, "Saint-Just passe au solaire !")
    c.setFillColor(TEXTE)
    c.setFont("Helvetica", 12.5)
    c.drawCentredString(WIDTH / 2, y - 20, "Merci pour votre mobilisation — et maintenant, rejoignez le projet !")

    # ----- Illustration -----
    y_scene = y - 218
    hauteur_scene = 140
    fond_degrade(c, marge, y_scene, largeur_utile, hauteur_scene, BLEU_CIEL, BLANC)
    c.setFillColor(HexColor("#81C784"))
    c.ellipse(marge - 30, y_scene - 14, WIDTH - marge + 30, y_scene + 16, stroke=0, fill=1)
    dessiner_soleil(c, marge + largeur_utile - 55, y_scene + hauteur_scene - 38, 22)
    sol = y_scene + 8
    dessiner_maison_solaire(c, WIDTH / 2 - 190, sol, 150, 62, 40)
    dessiner_maison_solaire(c, WIDTH / 2 - 10, sol, 190, 80, 52)
    dessiner_maison_solaire(c, WIDTH / 2 + 210, sol, 110, 50, 34)
    c.setFillColor(VERT_FONCE)
    c.setFont("Helvetica-BoldOblique", 10)
    c.drawCentredString(WIDTH / 2, y_scene - 8, "Des panneaux sur les toitures communales de Saint-Just")

    # ----- Trois encadres -----
    y_encadres = y_scene - 128
    h_encadre = 112
    w_encadre = (largeur_utile - 2 * 14) / 3
    encadre(
        c,
        marge,
        y_encadres,
        w_encadre,
        h_encadre,
        "Les réunions publiques",
        ["ont eu lieu : merci à toutes", "et à tous pour votre",
         "mobilisation ! Le projet", "prend racine à Saint-Just."],
        dessiner_coche,
        VERT,
    )
    encadre(
        c,
        marge + w_encadre + 14,
        y_encadres,
        w_encadre,
        h_encadre,
        "Le projet avance",
        ["Label Énergie Partagée", "obtenu, premières toitures",
         "solaires en cours dans le", "territoire : à nous !"],
        dessiner_eclair,
        SOLEIL,
    )
    encadre(
        c,
        marge + 2 * (w_encadre + 14),
        y_encadres,
        w_encadre,
        h_encadre,
        "Devenez actionnaire",
        ["Dès 50 €, 1 personne = 1 voix.",
         "250 € = 1 panneau posé.",
         "Souscription sur CoopHub", "ou directement en mairie."],
        dessiner_personnes,
        VERT,
    )

    # ----- Pastilles chiffres -----
    y_pastilles = y_encadres - 58
    for cx, haut, bas in [
        (WIDTH / 2 - 200, "8", "communes engagées"),
        (WIDTH / 2, "50 €", "pour devenir actionnaire"),
        (WIDTH / 2 + 200, "1", "panneau pour 250 €"),
    ]:
        pastille(c, cx, y_pastilles, 42, haut, bas)

    # ----- Bandeau d'appel a l'action -----
    h_cta = 86
    fond_degrade(c, 0, 0, WIDTH, h_cta, VERT_FONCE, VERT)
    c.setFillColor(BLANC)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(WIDTH / 2, h_cta - 34, "Envie de rejoindre l'aventure solaire ?")
    c.setFont("Helvetica", 10.5)
    c.drawCentredString(WIDTH / 2, h_cta - 52, "Souscrivez en ligne sur CoopHub, en mairie, ou rejoignez l'équipe citoyenne de Saint-Just.")
    c.setFont("Helvetica-Bold", 11)
    c.setFillColor(SOLEIL_CLAIR)
    c.drawCentredString(WIDTH / 2, h_cta - 70, "mairie@saintjust35.fr — 02 99 72 00 46 — eco@enr-citoyennes.fr")

    c.showPage()
    c.save()
    print("PDF genere :", NOM_PDF)


if __name__ == "__main__":
    generer()
