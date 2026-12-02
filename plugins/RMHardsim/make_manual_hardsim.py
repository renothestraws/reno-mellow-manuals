# Manuel RMHardsim (FR / EN) - reportlab + DejaVu (mise en page reprise de ../RMampsim/make_manual_ampsim.py)
# python3 make_manual_hardsim.py (dans ce dossier) -> RMHardsim_manuel_FR.pdf, RMHardsim_manual_EN.pdf
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, Image
pdfmetrics = __import__('reportlab.pdfbase.pdfmetrics', fromlist=['x'])
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('DV', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DVB', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
ACC = colors.HexColor('#6cd9c7'); DARK = colors.HexColor('#1d1f23'); GREY = colors.HexColor('#5b5f66'); TEAL = colors.HexColor('#2a9d8f')
VERSION = '1.0'
BASE = 'https://github.com/renothestraws/reno-mellow-manuals/raw/main/plugins/RMHardsim/'
HERE = os.path.dirname(os.path.abspath(__file__))
IMG_FACE = os.path.join(HERE, 'hardsim_face.png')
IMG_BROWSER = IMG_FACE
REPO = 'https://raw.githubusercontent.com/renothestraws/reno-mellow/main/index.xml'

FR = dict(
 file='RMHardsim_manuel_FR.pdf', other=('English version', BASE + 'RMHardsim_manual_EN.pdf'),
 sub="Lecteur de modèles Neural Amp Modeler (NAM) A2 de matériel de studio pour REAPER",
 foot='ReNo Mellow - RMHardsim %s - manuel' % VERSION,
 cap_face="La façade (rendu par le code du plug-in, couleur verte).", cap_browser='',
 call=("<b>À NE PAS OUBLIER : « ReNo Mellow - IR Buddy - Rescan RM IR »</b>",
       "RMHardsim ne lit pas directement les fichiers .nam : cette action les <b>convertit</b> et met à jour la liste des modèles. "
       "Lancez-la : <b>1.</b> une fois après l'installation ; <b>2.</b> chaque fois que vous ajoutez, renommez ou supprimez un .nam "
       "dans REAPER/Data/RM Hardware ; <b>3.</b> si le plug-in affiche « NO MODEL » ou si un modèle manque dans la liste."),
 hd=('Réglage', 'Plage', 'Effet'), hd2=('Geste', 'Effet'), hd3=('', ''), hd4=('Dossier / fichier', 'Contenu'), hd5=('', ''),
 S=[
  ('1. Présentation', [
   "<b>RMHardsim</b> est le compagnon de RMampsim pour le <b>matériel de studio</b> : il fait jouer des modèles <b>NAM A2</b> "
   "(Neural Amp Modeler) de préamplis, consoles, égaliseurs ou compresseurs à réglage fixe, magnétos ou pédales. "
   "Même moteur que RMampsim, <b>sans latence</b>, mais sans baffle ni EQ : on garde la couleur du matériel capturé.",
   "IMAGE_FACE",
   "Chaîne : entrée → INPUT et IN CAL → modèle NAM A2 (un modèle mono sur (L+R)/2, ou <b>un par canal</b> en STEREO) → "
   "bloqueur de continu → MIX (sec / traité) → OUTPUT → écrêteur de sécurité à 0 dBFS.",
   "Contrairement à RMampsim, il n'y a <b>pas de normalisation</b> : le modèle garde le gain du matériel capturé, comme l'appareil réel.",
   "Livré avec <b>3 modèles</b> faits par ReNo Mellow : <b>Tube EQ Smile</b> (égaliseur passif à lampes en « smile »), "
   "<b>British Console Color</b> (couleur de tranche de console) et <b>Sonic Enhancer</b> (excitateur de clarté).",
  ]),
  ('2. Installation', [
   "RMHardsim a besoin du paquet de scripts <b>IR Buddy</b> (commun avec RM1982Verb et RMampsim) : c'est lui qui convertit les modèles.",
   "BUL:<b>ReaPack</b> : dépôt ReNo Mellow (<i>%s</i>), catégorie <b>Color</b> → <b>RMHardsim</b>, et catégorie <b>Scripts</b> → "
   "<b>ReNo Mellow - IR Buddy</b> (version 1.4 ou plus)." % REPO,
   "BUL:<b>Sans ReaPack</b> : glissez <b>RMHardsim.ReaperPkg</b> puis <b>IR Buddy.ReaperPkg</b> dans la fenêtre de REAPER (7.86+).",
   "Ensuite, lancez une fois l'action <b>ReNo Mellow - IR Buddy - Rescan RM IR</b> (Actions &gt; Show action list).",
   "CALLOUT",
   "TABLE4",
   "<b>Fréquence d'échantillonnage</b> : les modèles NAM sont faits pour <b>48 kHz</b>. À une autre fréquence le plug-in fonctionne, "
   "mais le son s'écarte un peu de l'original.",
  ]),
  ('3. Choisir un modèle', [
   "BUL:<b>Cliquez sur le nom du modèle</b> : le navigateur s'ouvre (dossiers à gauche, modèles à droite ; molette pour défiler, "
   "clic pour charger). × ou un nouveau clic sur le nom le ferme.",
   "BUL:<b>Flèches &lt; &gt;</b> : modèle précédent / suivant du même dossier.",
   "BUL:<b>LITE / FULL</b> : les deux tailles d'un fichier A2. LITE est léger pour le processeur, FULL un peu plus fidèle mais plus lourd.",
   "BUL:<b>STEREO</b> : un modèle par canal (deux fois plus de calcul). Éteint : un seul modèle mono, sortie identique sur L et R.",
   "BUL:<b>ON</b> éteint : contournement propre, le signal passe sans traitement.",
   "La ligne sous le nom résume le modèle : taille, mono ou « x 2 channels », et le niveau de capture s'il est connu.",
  ]),
  ('4. Réglages', ['TABLE']),
  ('5. Ajouter vos modèles', [
   "BUL:<b>Trouver des modèles A2</b> : sur <b>tone3000.com</b> (catégories préampli, pédale, outboard…), prenez les modèles "
   "<b>A2-Full / A2-Lite</b>. Les anciens modèles A1 sont ignorés et listés par le Rescan.",
   "BUL:<b>Les ranger</b> : copiez les <b>.nam</b> dans <b>REAPER/Data/RM Hardware</b> (sous-dossiers permis ; action "
   "<b>ReNo Mellow - IR Buddy - Open RM Hardware folder</b>), puis lancez <b>Rescan RM IR</b>. Les modèles d'amplis restent dans RM Amp "
   "(RMampsim) : les deux listes sont séparées.",
   "BUL:<b>Capturer votre matériel</b> : l'action <b>Capture for NAM</b> fonctionne comme pour RMampsim (voir son manuel, sections 6 et 7) : "
   "un plug-in en rendu hors ligne, ou un appareil réel via <b>ReaInsert</b> en temps réel. Sur TONE3000, choisissez le type "
   "<b>Outboard</b> ou <b>Pedal</b>, puis rangez le .nam obtenu dans RM Hardware. Un compresseur se capture à un réglage fixe : "
   "le modèle reproduit ce réglage pour un niveau d'entrée proche de celui de la capture.",
   "Les modèles téléchargés appartiennent à leurs auteurs : gardez-les pour votre usage, ne les redistribuez pas sans leur accord.",
  ]),
  ('6. Souris et clavier', ['TABLE2']),
  ('7. Questions fréquentes', [
   "QA:« NO MODEL » ou liste vide|Lancez <b>Rescan RM IR</b> (IR Buddy 1.4 ou plus), puis rouvrez le navigateur.",
   "QA:Mon modèle n'apparaît pas|C'est un modèle A1, il est rangé dans RM Amp au lieu de RM Hardware, ou le Rescan n'a pas été relancé.",
   "QA:C'est trop fort / ça sature|Le modèle garde le gain du matériel : baissez INPUT ou OUTPUT, ou utilisez MIX pour doser l'effet.",
   "QA:La charge processeur est élevée|Passez en <b>LITE</b> et coupez STEREO si la source est mono.",
  ]),
 ],
 rows=[('ON', 'ON / OFF', 'Modèle en service. OFF = contournement.'),
       ('Modèle', 'navigateur, &lt; &gt;', 'Modèle NAM A2 de REAPER/Data/RM Hardware.'),
       ('LITE / FULL', '', 'Taille du modèle : léger ou plus fidèle.'),
       ('STEREO', 'ON / OFF', 'Un modèle par canal (ON) ou un modèle mono (OFF).'),
       ('INPUT', '-24 – +24 dB', "Gain avant le modèle : plus de couleur et de saturation vers la droite."),
       ('IN CAL', 'OFF, 0 – 30 dBu', "Niveau de votre interface pour 0 dBFS. Utilisé quand le modèle mémorise son niveau de capture ; grisé sinon."),
       ('MIX', '0 – 100 %', 'Sec / traité (traitement parallèle). 100 % par défaut.'),
       ('OUTPUT', '-24 – +12 dB', 'Niveau après le mélange.'),
       ('Indicateurs IN / OUT', '', "Niveaux d'entrée et de sortie, L et R (dBFS).")],
 rows2=[('Glisser un potard (vertical)', 'Régler ; Maj = fin ; molette aussi.'),
        ('Ctrl-clic (Cmd-clic) sur un potard', 'Valeur par défaut.'),
        ('Clic sur une valeur / double-clic sur un potard', 'La taper : 3, -6, off ; Entrée = OK, Échap = annuler.'),
        ('Clic sur le nom du modèle', 'Ouvre / ferme le navigateur.'),
        ('Double-clic sur « RMHardsim »', 'Couleur verte / orange.'),
        ('Tirer le coin de la fenêtre', "Redimensionne l'interface (50 à 300 %).")],
 rows3=[], rows5=[],
 rows4=[('REAPER/Data/RM Hardware/ReNo Mellow', 'Les 3 modèles d\'usine. Vos modèles vont dans REAPER/Data/RM Hardware.'),
        ('REAPER/Data/RMIRIndex', 'Index et modèles convertis écrits par le Rescan (ne pas modifier).')],
)

EN = dict(
 file='RMHardsim_manual_EN.pdf', other=('Version française', BASE + 'RMHardsim_manuel_FR.pdf'),
 sub="Neural Amp Modeler (NAM) A2 player for studio hardware, for REAPER",
 foot='ReNo Mellow - RMHardsim %s - manual' % VERSION,
 cap_face="The interface (drawn by the plug-in code, green colour).", cap_browser='',
 call=("<b>DON'T FORGET: \"ReNo Mellow - IR Buddy - Rescan RM IR\"</b>",
       "RMHardsim does not read .nam files directly: this action <b>converts</b> them and updates the model list. Run it: <b>1.</b> once "
       "after installing; <b>2.</b> each time you add, rename or delete a .nam in REAPER/Data/RM Hardware; <b>3.</b> if the plug-in shows "
       "\"NO MODEL\" or a model is missing from the list."),
 hd=('Control', 'Range', 'What it does'), hd2=('Gesture', 'What it does'), hd3=('', ''), hd4=('Folder / file', 'Content'), hd5=('', ''),
 S=[
  ('1. Overview', [
   "<b>RMHardsim</b> is RMampsim's companion for <b>studio hardware</b>: it plays <b>NAM A2</b> (Neural Amp Modeler) models of preamps, "
   "consoles, EQs or compressors at a fixed setting, tape machines or pedals. Same engine as RMampsim, <b>zero latency</b>, but no "
   "cabinet and no EQ: you keep the colour of the captured gear.",
   "IMAGE_FACE",
   "Signal flow: input → INPUT and IN CAL → NAM A2 model (one mono model on (L+R)/2, or <b>one per channel</b> in STEREO) → DC blocker → "
   "MIX (dry / processed) → OUTPUT → safety clipper at 0 dBFS.",
   "Unlike RMampsim there is <b>no normalisation</b>: the model keeps the gain of the captured gear, like the real unit.",
   "Comes with <b>3 models</b> made by ReNo Mellow: <b>Tube EQ Smile</b> (passive tube EQ set to a \"smile\"), <b>British Console Color</b> "
   "(console channel colour) and <b>Sonic Enhancer</b> (clarity enhancer).",
  ]),
  ('2. Installation', [
   "RMHardsim needs the <b>IR Buddy</b> script package (shared with RM1982Verb and RMampsim): it converts the models.",
   "BUL:<b>ReaPack</b>: ReNo Mellow repository (<i>%s</i>), category <b>Color</b> → <b>RMHardsim</b>, and category <b>Scripts</b> → "
   "<b>ReNo Mellow - IR Buddy</b> (version 1.4 or later)." % REPO,
   "BUL:<b>Without ReaPack</b>: drop <b>RMHardsim.ReaperPkg</b> then <b>IR Buddy.ReaperPkg</b> onto the REAPER window (7.86+).",
   "Then run the <b>ReNo Mellow - IR Buddy - Rescan RM IR</b> action once (Actions &gt; Show action list).",
   "CALLOUT",
   "TABLE4",
   "<b>Sample rate</b>: NAM models are made for <b>48 kHz</b>. At another rate the plug-in works, but the sound drifts a little from the original.",
  ]),
  ('3. Choosing a model', [
   "BUL:<b>Click the model name</b>: the browser opens (folders on the left, models on the right; mouse wheel to scroll, click to load). "
   "× or another click on the name closes it.",
   "BUL:<b>&lt; &gt; arrows</b>: previous / next model in the same folder.",
   "BUL:<b>LITE / FULL</b>: the two sizes of an A2 file. LITE is light on the CPU, FULL a bit more accurate but heavier.",
   "BUL:<b>STEREO</b>: one model per channel (twice the CPU). Off: a single mono model, same output on L and R.",
   "BUL:<b>ON</b> off: clean bypass, the signal goes through untouched.",
   "The line under the name sums up the model: size, mono or \"x 2 channels\", and the capture level when known.",
  ]),
  ('4. Controls', ['TABLE']),
  ('5. Adding your models', [
   "BUL:<b>Find A2 models</b>: on <b>tone3000.com</b> (preamp, pedal, outboard...), take the <b>A2-Full / A2-Lite</b> models. Older A1 models "
   "are skipped and listed by the Rescan.",
   "BUL:<b>Store them</b>: copy the <b>.nam</b> files into <b>REAPER/Data/RM Hardware</b> (sub-folders allowed; "
   "<b>ReNo Mellow - IR Buddy - Open RM Hardware folder</b> action), then run <b>Rescan RM IR</b>. Amp models stay in RM Amp (RMampsim): "
   "the two lists are separate.",
   "BUL:<b>Capture your gear</b>: the <b>Capture for NAM</b> action works as for RMampsim (see its manual, sections 6 and 7): a plug-in rendered "
   "offline, or real hardware through <b>ReaInsert</b> in real time. On TONE3000 choose the <b>Outboard</b> or <b>Pedal</b> type, then put "
   "the .nam in RM Hardware. A compressor is captured at a fixed setting: the model reproduces it for an input level close to the capture.",
   "Downloaded models belong to their authors: keep them for your own use, don't redistribute them without their consent.",
  ]),
  ('6. Mouse and keyboard', ['TABLE2']),
  ('7. FAQ', [
   "QA:\"NO MODEL\" or an empty list|Run <b>Rescan RM IR</b> (IR Buddy 1.4 or later), then open the browser again.",
   "QA:My model does not show up|It is an A1 model, it sits in RM Amp instead of RM Hardware, or the Rescan was not run again.",
   "QA:It is too loud / it distorts|The model keeps the gear's gain: lower INPUT or OUTPUT, or use MIX to blend the effect.",
   "QA:The CPU load is high|Switch to <b>LITE</b> and turn STEREO off for a mono source.",
  ]),
 ],
 rows=[('ON', 'ON / OFF', 'Model on. OFF = bypass.'),
       ('Model', 'browser, &lt; &gt;', 'NAM A2 model from REAPER/Data/RM Hardware.'),
       ('LITE / FULL', '', 'Model size: light or more accurate.'),
       ('STEREO', 'ON / OFF', 'One model per channel (ON) or one mono model (OFF).'),
       ('INPUT', '-24 – +24 dB', 'Gain before the model: more colour and drive to the right.'),
       ('IN CAL', 'OFF, 0 – 30 dBu', 'Level of your interface for 0 dBFS. Used when the model stores its capture level; greyed out otherwise.'),
       ('MIX', '0 – 100 %', 'Dry / processed (parallel processing). 100 % by default.'),
       ('OUTPUT', '-24 – +12 dB', 'Level after the mix.'),
       ('IN / OUT meters', '', 'Input and output levels, L and R (dBFS).')],
 rows2=[('Drag a knob (vertical)', 'Adjust; Shift = fine; mouse wheel too.'),
        ('Ctrl-click (Cmd-click) a knob', 'Default value.'),
        ('Click a value / double-click a knob', 'Type it: 3, -6, off; Enter = OK, Esc = cancel.'),
        ('Click the model name', 'Opens / closes the browser.'),
        ('Double-click "RMHardsim"', 'Green / orange colour.'),
        ('Drag the window corner', 'Resizes the interface (50 to 300 %).')],
 rows3=[], rows5=[],
 rows4=[('REAPER/Data/RM Hardware/ReNo Mellow', 'The 3 factory models. Your models go in REAPER/Data/RM Hardware.'),
        ('REAPER/Data/RMIRIndex', 'Index and converted models written by the Rescan (do not edit).')],
)

st_body = ParagraphStyle('b', fontName='DV', fontSize=8.8, leading=12, spaceAfter=3, textColor=DARK)
st_h = ParagraphStyle('h', fontName='DVB', fontSize=13, leading=17, spaceBefore=8, spaceAfter=4, textColor=TEAL, keepWithNext=1)
st_bul = ParagraphStyle('u', parent=st_body, leftIndent=14, bulletIndent=4, spaceAfter=2)
st_cell = ParagraphStyle('c', fontName='DV', fontSize=8.5, leading=11, textColor=DARK)
st_cellb = ParagraphStyle('cb', fontName='DVB', fontSize=8.5, leading=11, textColor=DARK)
st_q = ParagraphStyle('q', fontName='DVB', fontSize=9.5, leading=13, spaceBefore=3, textColor=DARK, keepWithNext=1)
st_cap = ParagraphStyle('cap', fontName='DV', fontSize=7.5, textColor=GREY, spaceAfter=6)

def tbl(head, rows, widths):
    data = [[Paragraph(h, st_cellb) for h in head]] + [[Paragraph(c, st_cellb if i == 0 else st_cell) for i, c in enumerate(r)] for r in rows]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), ACC), ('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#c9ccd1')),
                           ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f2f4f6')]),
                           ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3)]))
    return t

def callout(L, W):
    t = Table([[Paragraph(L['call'][0], ParagraphStyle('ct', fontName='DVB', fontSize=10.5, leading=14, textColor=DARK))],
               [Paragraph(L['call'][1], ParagraphStyle('cbx', fontName='DV', fontSize=9, leading=12.5, textColor=DARK))]], colWidths=[W])
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#dff7f3')), ('BOX', (0, 0), (-1, -1), 2, TEAL),
                           ('LEFTPADDING', (0, 0), (-1, -1), 10), ('RIGHTPADDING', (0, 0), (-1, -1), 10),
                           ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 5)]))
    return [Spacer(1, 3), t, Spacer(1, 6)]

def build(L):
    def deco(c, d):
        c.saveState(); c.setFillColor(ACC); c.rect(0, A4[1] - 6*mm, A4[0], 6*mm, fill=1, stroke=0)
        c.setFont('DV', 8); c.setFillColor(GREY); c.drawString(18*mm, 10*mm, L['foot'])
        c.drawRightString(A4[0] - 18*mm, 10*mm, str(d.page)); c.restoreState()
    doc = BaseDocTemplate(os.path.join(HERE, L['file']), pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=15*mm,
                          bottomMargin=16*mm, title='RMHardsim', author='ReNo Mellow')
    W = A4[0] - 36*mm
    doc.addPageTemplates([PageTemplate(frames=[Frame(18*mm, 16*mm, W, A4[1] - 31*mm, id='f')], onPage=deco)])
    s = [Paragraph('ReNo Mellow', ParagraphStyle('k', fontName='DVB', fontSize=10, textColor=GREY)),
         Paragraph('RMHardsim', ParagraphStyle('t', fontName='DVB', fontSize=24, leading=28, textColor=DARK)),
         Paragraph(L['sub'], ParagraphStyle('s', fontName='DV', fontSize=12, leading=16, textColor=GREY, spaceAfter=4)),
         Paragraph('Version %s &nbsp;·&nbsp; <link href="%s" color="#2a9d8f">%s</link>' % (VERSION, L['other'][1], L['other'][0]),
                   ParagraphStyle('v', fontName='DV', fontSize=9, textColor=GREY, spaceAfter=6))]
    for title, paras in L['S']:
        s.append(Paragraph(title, st_h if paras[0] != 'TABLE' else ParagraphStyle('h2', parent=st_h, keepWithNext=0)))
        for p in paras:
            if p == 'IMAGE_FACE':
                s.append(Image(IMG_FACE, width=W*0.85, height=W*0.85*352/860)); s.append(Paragraph(L['cap_face'], st_cap))
            elif p == 'IMAGE_BROWSER':
                s.append(Image(IMG_BROWSER, width=W*0.7, height=W*0.7*470/1060)); s.append(Paragraph(L['cap_browser'], st_cap))
            elif p == 'CALLOUT': s.extend(callout(L, W))
            elif p == 'TABLE': s.append(tbl(L['hd'], L['rows'], [36*mm, 30*mm, W - 66*mm])); s.append(Spacer(1, 4))
            elif p == 'TABLE2': s.append(tbl(L['hd2'], L['rows2'], [62*mm, W - 62*mm])); s.append(Spacer(1, 4))
            elif p == 'TABLE3': s.append(tbl(L['hd3'], L['rows3'], [44*mm, W - 44*mm])); s.append(Spacer(1, 4))
            elif p == 'TABLE5': s.append(tbl(L['hd5'], L['rows5'], [34*mm, W - 34*mm])); s.append(Spacer(1, 4))
            elif p == 'TABLE4': s.append(tbl(L['hd4'], L['rows4'], [58*mm, W - 58*mm])); s.append(Spacer(1, 4))
            elif p.startswith('BUL:'): s.append(Paragraph(p[4:], st_bul, bulletText='•'))
            elif p.startswith('QA:'):
                q, a = p[3:].split('|', 1); s.append(Paragraph(q, st_q)); s.append(Paragraph(a, st_body))
            elif p.startswith('<b>') and p.endswith('</b>'):
                s.append(Paragraph(p, ParagraphStyle('sub3', parent=st_body, fontName='DVB', fontSize=9.5, spaceBefore=4, keepWithNext=1)))
            else: s.append(Paragraph(p, st_body))
    doc.build(s)

if __name__ == '__main__':
    for L in (FR, EN): build(L)
