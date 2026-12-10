"""Construit les planches logo du bandeau.

EmblÃ¨me conservÃ© tel quel ; pilule et Â« Reconnue d'utilité publique Â» rendus en
vectoriel (Inter du site) pour rester lisibles Ã  300 px de large.

Planche A (logo-banniere*.png, bandeau) : emblÃ¨me + titre + pilule lisible.
Planche B (logo-end*.png, footer sombre)     : pilule + titre, texte clair.
"""
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
import sys

INTER_WOFF2 = 'assets/fonts/Inter-normal-300_700-latin.woff2'
INTER_TTF = '_tmp_inter.ttf'

tt = TTFont(INTER_WOFF2)
tt.flavor = None
tt.save(INTER_TTF)

TTFont(INTER_TTF).save('_tmp_inter_bold.ttf')
# Inter variable : on fixe les instances sur l'axe de graisse.
_VAR = 'wght'
for weight, out in ((700, '_tmp_inter_bold.ttf'), (600, '_tmp_inter_semi.ttf')):
    f = TTFont(INTER_WOFF2)
    f.flavor = None
    if 'fvar' in f:
        for axis in f['fvar'].axes:
            if axis.axisTag == _VAR:
                axis.defaultValue = weight
                axis.minValue, axis.maxValue = weight, weight
    f.save(out if 'semi' not in out else out)

GREEN = (26, 122, 66, 255)
PALE = (233, 246, 238, 255)


def draw_end(img, x, h, title_px, pill_px, light=False):
    d = ImageDraw.Draw(img)
    f_title = ImageFont.truetype('_tmp_inter_bold.ttf', title_px)
    f_pill = ImageFont.truetype('_tmp_inter_semi.ttf', pill_px)
    ink = (255, 255, 255, 255) if light else (24, 33, 36, 255)
    sep = (255, 255, 255, 160) if light else GREEN
    label = "Reconnue d'utilité publique"

    d.rounded_rectangle([x, int(h * .17), x + 8, int(h * .83)], 4, fill=sep)
    tx = x + 48
    d.text((tx, int(h * .15)), 'FONDATION THIERNO AHMAD BARRO', font=f_title, fill=ink)

    bb = d.textbbox((0, 0), label, font=f_pill)
    pw, ph = bb[2] - bb[0], bb[3] - bb[1]
    padx, pady = int(pill_px * .6), int(pill_px * .36)
    y = int(h * .52)
    d.rounded_rectangle([tx, y, tx + pw + 2 * padx, y + ph + 2 * pady],
                        int((ph + pady * 2) / 2),
                        fill=(255, 255, 255, 22) if light else PALE,
                        outline=(255, 255, 255, 150) if light else GREEN,
                        width=max(2, pill_px // 12))
    d.text((tx + padx - bb[0], y + pady - bb[1]), label, font=f_pill,
           fill=(255, 255, 255, 235) if light else GREEN)
    return tx + pw + 2 * padx


def planche_bandeau(src, out, width_h=560):
    """EmblÃ¨me d'origine retaillÃ© + bloc texte vectoriel."""
    emblem = Image.open(src).convert('RGBA').crop((0, 0, 674, 560))
    h = width_h
    emblem = emblem.resize((round(emblem.width * h / emblem.height), h), Image.LANCZOS)
    title_px, pill_px = 112, 54
    probe = Image.new('RGBA', (1, 1))
    # largeur nÃ©cessaire au bloc texte
    f_title = ImageFont.truetype('_tmp_inter_bold.ttf', title_px)
    f_pill = ImageFont.truetype('_tmp_inter_semi.ttf', pill_px)
    d = ImageDraw.Draw(probe)
    tw = d.textbbox((0, 0), 'FONDATION THIERNO AHMAD BARRO', font=f_title)[2]
    bb = d.textbbox((0, 0), "Reconnue d'utilité publique", font=f_pill)
    pw = bb[2] + 2 * int(pill_px * .6)
    w = emblem.width + 48 + max(tw, pw) + 60
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    img.alpha_composite(emblem, (0, 0))
    draw_end(img, emblem.width + 24, h, title_px, pill_px)
    img.save(out)
    print('ecrit', out, img.size)


if __name__ == '__main__':
    planche_bandeau('assets/img/logo-banniere@2x.png', 'assets/img/logo-banniere@2x.png')
    # version 1x et favicons
    img = Image.open('assets/img/logo-banniere@2x.png')
    for width, name in ((600, 'logo-banniere.png'),):
        im = img.resize((width, round(img.height * width / img.width)), Image.LANCZOS)
        im.save('assets/img/' + name)
        print('ecrit', name, im.size)

