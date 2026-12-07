# Manuel RM68sDrums 1.1 (FR / EN) - ReNo Mellow
import sys, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Image,
                                Table, TableStyle, PageBreak, KeepTogether)

HERE = os.path.dirname(os.path.abspath(__file__))
NPKG = int(os.environ.get('NPKG', '3'))  # nombre de paquets Samples
ACC = colors.HexColor('#3fb8a5'); DARK = colors.HexColor('#1d1f22'); GREY = colors.HexColor('#5a5e66')
LIGHT = colors.HexColor('#eef7f5')

st = {
 'title': ParagraphStyle('t', fontName='Helvetica-Bold', fontSize=30, textColor=ACC, leading=34),
 'sub': ParagraphStyle('s', fontName='Helvetica', fontSize=12, textColor=GREY, leading=16, spaceAfter=10),
 'h1': ParagraphStyle('h1', fontName='Helvetica-Bold', fontSize=16, textColor=ACC, leading=20, spaceBefore=10, spaceAfter=6),
 'h2': ParagraphStyle('h2', fontName='Helvetica-Bold', fontSize=11.5, textColor=DARK, leading=15, spaceBefore=8, spaceAfter=3),
 'p': ParagraphStyle('p', fontName='Helvetica', fontSize=10, textColor=DARK, leading=14, spaceAfter=5),
 'b': ParagraphStyle('b', fontName='Helvetica', fontSize=10, textColor=DARK, leading=13.5, leftIndent=12, bulletIndent=2, spaceAfter=2),
 'cap': ParagraphStyle('c', fontName='Helvetica-Oblique', fontSize=8.5, textColor=GREY, leading=11, spaceAfter=8),
 'cell': ParagraphStyle('cell', fontName='Helvetica', fontSize=9, textColor=DARK, leading=11.5),
 'cellb': ParagraphStyle('cellb', fontName='Helvetica-Bold', fontSize=9, textColor=colors.white, leading=11.5),
 'note': ParagraphStyle('n', fontName='Helvetica', fontSize=9.5, textColor=DARK, leading=13),
}

def P(t, s='p'): return Paragraph(t, st[s])
def B(items): return [Paragraph(t, st['b'], bulletText='•') for t in items]
def shot(name, cap):
    w = 180 * mm
    return KeepTogether([Image(os.path.join(HERE, f'68_{name}.png'), width=w, height=w * 1120 / 2480), P(cap, 'cap')])
def table(head, rows, widths):
    data = [[P(h, 'cellb') for h in head]] + [[P(c, 'cell') for c in r] for r in rows]
    t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), ACC), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, LIGHT]), ('GRID', (0, 0), (-1, -1), 0.3, colors.HexColor('#c9d3d1')),
        ('LEFTPADDING', (0, 0), (-1, -1), 4), ('RIGHTPADDING', (0, 0), (-1, -1), 4), ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3)]))
    return t
def box(title, text):
    t = Table([[P(f'<b>{title}</b>', 'note')], [P(text, 'note')]], colWidths=[180 * mm])
    t.setStyle(TableStyle([('BOX', (0, 0), (-1, -1), 1.2, ACC), ('BACKGROUND', (0, 0), (-1, -1), LIGHT),
        ('LEFTPADDING', (0, 0), (-1, -1), 8), ('RIGHTPADDING', (0, 0), (-1, -1), 8)]))
    return t

def build(lang):
    F = lang == 'fr'
    T = (lambda fr, en: fr) if F else (lambda fr, en: en)
    N = 'RM68sDrums'
    out = os.path.join(HERE, f"{N}_{'manuel_FR' if F else 'manual_EN'}.pdf")
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm, topMargin=16 * mm, bottomMargin=16 * mm,
                          title=N + ' 1.2 - ' + T('Manuel', 'Manual'), author='ReNo Mellow')
    def deco(c, d):
        c.saveState(); c.setStrokeColor(ACC); c.setLineWidth(1.2); c.line(15 * mm, 287 * mm, 195 * mm, 287 * mm)
        c.setFont('Helvetica', 8); c.setFillColor(GREY)
        c.drawString(15 * mm, 10 * mm, N + ' 1.2 - ReNo Mellow')
        c.drawRightString(195 * mm, 10 * mm, f"Page {d.page}"); c.restoreState()
    doc.addPageTemplates([PageTemplate('p', [Frame(15 * mm, 16 * mm, 180 * mm, 265 * mm, id='f')], onPage=deco)])
    s = []
    s += [Spacer(1, 6 * mm), P(N, 'title'),
          P(T('Batterie virtuelle JSFX pour REAPER - version 1.2 - ReNo Mellow',
              'Virtual drum kit JSFX for REAPER - version 1.2 - ReNo Mellow'), 'sub'),
          shot('mixer', T('Page MIXER (thème vert par défaut).', 'MIXER page (green theme by default).')),
          P(T('Présentation', 'Overview'), 'h1'),
          P(T("RM68sDrums est une batterie virtuelle au son de la fin des années 60, construite sur les moteurs de "
              "RMsamaraDrums et RM90sRockDrums autour d'<b>un seul kit</b>. Chaque coup est joué à partir d'échantillons à 10 "
              "canaux : un micro direct (<b>Dry</b>) sur le kick, la caisse claire, les toms et le hi-hat, les <b>overheads</b>, "
              "une <b>room</b>, un micro <b>FOK</b> (front of kit, devant la grosse caisse) et un <b>hall</b>. Comme en 1968, "
              "les cymbales et les percussions n'ont pas de micro de proximité : on les entend dans les overheads et les micros "
              "d'ambiance. Le moteur choisit la couche selon la force du coup, alterne les variantes (round robins), évite de "
              "répéter le même échantillon et fait réagir chaque pièce comme un vrai fût ou une vraie cymbale : c'est la fin de "
              "l'effet « mitraillette ».",
              "RM68sDrums is a virtual drum kit with a late-60s sound, built on the RMsamaraDrums and RM90sRockDrums engines "
              "around <b>one single kit</b>. Every hit is played from 10-channel samples: a close mic (<b>Dry</b>) on the kick, "
              "snare, toms and hi-hat, the <b>overheads</b>, a <b>room</b>, a <b>FOK</b> mic (front of kit, in front of the bass "
              "drum) and a <b>hall</b>. As in 1968, the cymbals and percussion have no close mic: you hear them in the overheads "
              "and the ambience mics. The engine picks the layer from the strength of the hit, rotates the variations (round "
              "robins), avoids repeating the same sample and makes each piece behave like a real shell or cymbal: no more "
              "machine-gun effect.")),
          P(T("<b>Polarité</b> : à la construction du kit, la polarité de chaque micro a été comparée aux overheads, couche "
              "par couche. Un micro n'est inversé que si l'inversion renforce la somme avec les autres micros : le moteur "
              "inverse ainsi automatiquement le Dry du kick et la room du kick et des deux toms.",
              "<b>Polarity</b>: when the kit was built, the polarity of every mic was compared to the overheads, layer by "
              "layer. A mic is inverted only when this strengthens the sum with the other mics: the engine thus inverts the "
              "kick Dry and the room of the kick and both toms automatically.")),
          P(T("Le mixeur interne n'a aucun effet : il dose, place et répartit les sons. Chaque tranche peut sortir sur "
              "sa propre sortie pour être traitée dans REAPER avec vos plug-ins. Des presets d'usine donnent des points de "
              "départ (Natural, Close, Claustrophobic, Legends, Stereo Experiment).",
              "The internal mixer has no effects: it balances, pans and routes. Every strip can feed its own output so "
              "you can process it in REAPER with your own plug-ins. Factory presets give starting points (Natural, "
              "Close, Claustrophobic, Legends, Stereo Experiment).")),
          P(T('Le kit', 'The kit'), 'h2'),
          P(T("Kick, Snare (centre, rimshot, side stick), 2 toms (centre, rimshot, cercle seul), Hi-hat (Tight, Close, "
              "Open 1 à 5, pédale, ching), Ride (tip, bell, crash), Crash 1, Crash 2 et Crash 3 avec leurs chokes, clap, "
              "stick, tambourin (frappé et secoué) : 32 articulations, 460 couches.",
              "Kick, Snare (center, rimshot, side stick), 2 toms (center, rimshot, rim only), Hi-hat (Tight, Close, Open 1 "
              "to 5, pedal, ching), Ride (tip, bell, crash), Crash 1, Crash 2 and Crash 3 with their chokes, clap, stick, "
              "tambourine (hit and shake): 32 articulations, 460 layers.")),
          PageBreak()]
    s += [P(T('Installation', 'Installation'), 'h1'),
          P(T("<b>Avec ReaPack</b> : installez RM68sDrums depuis le dépôt ReNo Mellow (le kit est inclus).",
              "<b>With ReaPack</b>: install RM68sDrums from the ReNo Mellow repository (the kit is included).")),
          P(T("<b>Sans ReaPack</b> : glissez dans la fenêtre de REAPER, <b>l'un après l'autre</b> (REAPER n'en installe qu'un "
              f"à la fois), <b>RM68sDrums.ReaperPkg</b> puis les {NPKG} paquets <b>RM68sDrums Samples</b>. Ils installent :",
              "<b>Without ReaPack</b>: drag into the REAPER window, <b>one after the other</b> (REAPER installs one at a "
              f"time), <b>RM68sDrums.ReaperPkg</b> and then the {NPKG} <b>RM68sDrums Samples</b> packages. They install:"))]
    s += B([T("le plug-in et ses presets : <i>Effects/ReNo Mellow/Instruments/</i> ;", "the plug-in and its presets: <i>Effects/ReNo Mellow/Instruments/</i>;"),
            T("le kit : <i>Data/RM68sDrums/</i> (index <i>RM68sDrums_kit.txt</i> et les échantillons WAV) ;",
              'the kit: <i>Data/RM68sDrums/</i> (index <i>RM68sDrums_kit.txt</i> and the WAV samples);'),
            T("la carte de noms de notes <i>RM68sDrums.txt</i> (à charger dans l'éditeur MIDI : Notes > Note names > Load) ;",
              'the note-name map <i>RM68sDrums.txt</i> (load it in the MIDI editor: Notes > Note names > Load);'),
            T("l'action <b>RM68sDrums - Save map</b> (liste des actions).", 'the <b>RM68sDrums - Save map</b> action (Actions list).')])
    s += [P(T("Insérez ensuite <b>RM68sDrums</b> sur une piste MIDI (catégorie Instruments). Le kit se charge en arrière-plan "
              "en quelques secondes ; l'en-tête affiche <b>KIT LOADED 485 MB</b> une fois terminé. Si un fichier manque, "
              "l'en-tête affiche son nom (MISSING …) et le plug-in réessaie toutes les 3 secondes : il suffit d'installer le "
              "paquet manquant, sans recharger le plug-in.",
              "Then insert <b>RM68sDrums</b> on a MIDI track (Instruments category). The kit loads in the background in a "
              "few seconds; the header shows <b>KIT LOADED 485 MB</b> when done. If a file is missing, the header shows its "
              "name (MISSING …) and the plug-in retries every 3 seconds: just install the missing package, no need to reload "
              "the plug-in.")),
          P(T('Sorties multiples', 'Multiple outputs'), 'h2'),
          P(T("Le plug-in a 15 sorties. Pour les utiliser, augmentez le nombre de canaux de la piste (16) et envoyez chaque "
              "sortie vers une piste de destination, ou utilisez les pins du plug-in.",
              "The plug-in has 15 outputs. To use them, raise the number of track channels (16) and send each output to a "
              "destination track, or use the plug-in pins."))]
    s += [table([T('Sorties', 'Outputs'), T('Contenu', 'Content')], [
        ['1-2', T('Main (mixage stéréo)', 'Main (stereo mix)')],
        ['3-7', 'Kick, Snare, Tom 1, Tom 2, Hi-hat (mono, Dry)'],
        ['8-15', T('OH, Room, FOK, Hall (stéréo)', 'OH, Room, FOK, Hall (stereo)')]], [30, 150]),
          Spacer(1, 4 * mm),
          P(T('Utilisation de la souris et du clavier', 'Mouse and keyboard'), 'h2')]
    s += B([T('glisser verticalement : changer une valeur ; <b>Shift</b> : réglage fin ; molette : pas à pas ;',
              'vertical drag: change a value; <b>Shift</b>: fine; mouse wheel: step by step;'),
            T('<b>Ctrl-clic</b> (Cmd-clic) : valeur par défaut ;', '<b>Ctrl-click</b> (Cmd-click): default value;'),
            T("clic sur une valeur (ou double-clic sur un réglage de la page KIT) : saisie au clavier, Entrée pour valider, "
              "Échap pour annuler (ex. <i>-3,5</i>, <i>L30</i>, <i>R25</i>, <i>C</i>) ;",
              'click a value (or double-click a KIT page setting): type it, Enter to confirm, Esc to cancel (e.g. <i>-3.5</i>, '
              '<i>L30</i>, <i>R25</i>, <i>C</i>);'),
            T('double-clic sur le nom <b>RM68sDrums</b> : bascule vert / orange ;', 'double-click the <b>RM68sDrums</b> name: green / orange theme;'),
            T('tirer le coin de la fenêtre flottante : agrandir ou réduire la façade.', 'drag the corner of the floating window: resize the panel.')])
    s += [P(T("Sous les onglets, une rangée de témoins s'allume pour chaque pièce jouée ; à droite, <b>CC4</b> affiche la "
              "position de la pédale de hi-hat reçue.",
              "Under the tabs, a row of lights shows each piece being played; on the right, <b>CC4</b> shows the hi-hat pedal "
              "position received.")),
          PageBreak()]
    s += [P('MIXER', 'h1'), shot('mixer', T('Page MIXER.', 'MIXER page.')),
          P(T("9 tranches + Master : Kick, Snare, Tom 1, Tom 2 et Hi-hat (Dry), puis OH, Room, FOK et Hall. La ride, les "
              "crashes, le clap, le stick et le tambourin n'ont pas de micro de proximité : leur niveau dans chaque micro se "
              "règle dans la page KIT. De haut en bas :",
              "9 strips + Master: Kick, Snare, Tom 1, Tom 2 and Hi-hat (Dry), then OH, Room, FOK and Hall. The ride, crashes, "
              "clap, stick and tambourine have no close mic: their level in each mic is set on the KIT page. From top to "
              "bottom:"))]
    s += B([T('<b>témoin</b> : la tranche joue ;', '<b>light</b>: the strip is playing;'),
            T('<b>pan</b> : panoramique à puissance constante pour les tranches mono, balance pour les tranches stéréo ;',
              '<b>pan</b>: constant-power pan for mono strips, balance for stereo strips;'),
            T('<b>M</b> mute, <b>S</b> solo, <b>Ø</b> inversion de polarité ;', '<b>M</b> mute, <b>S</b> solo, <b>Ø</b> polarity invert;'),
            T("<b>routage</b> (clic pour changer) : <b>MAIN</b> (dans le mixage 1-2), <b>DIRECT</b> (uniquement sur sa sortie), "
              "<b>MAIN + DIRECT</b> (les deux) ;",
              '<b>routing</b> (click to change): <b>MAIN</b> (in the 1-2 mix), <b>DIRECT</b> (its own output only), '
              '<b>MAIN + DIRECT</b> (both);'),
            T('<b>fader</b> de -60 à +12 dB et crête-mètre ; valeur en dB en bas.', '<b>fader</b> from -60 to +12 dB with peak meter; dB value at the bottom.')])
    s += [P(T("Valeurs par défaut : faders à 0 dB ; pans Tom 1 R15, Tom 2 L39, Hi-hat R21, le reste au centre.",
              "Defaults: faders at 0 dB; pans Tom 1 R15, Tom 2 L39, Hi-hat R21, the rest centred.")),
          box(T('Sortie directe', 'Direct output'),
              T("Une sortie directe contient le Dry de la pièce après fader, polarité et mute. Les micros d'ambiance "
                "(OH, room, FOK, hall) ont leurs propres tranches et sorties.",
                "A direct output carries the piece's Dry after fader, polarity and mute. The ambience mics (OH, room, "
                "FOK, hall) have their own strips and outputs.")),
          PageBreak()]
    s += [P('KIT', 'h1'), shot('kit', T('Page KIT.', 'KIT page.')),
          P(T("Un clic sur le nom d'une pièce la fait jouer (pré-écoute), avec les réglages actuels du mixeur.", 'Click a piece name to hear it (preview), with the current mixer settings.')),
          P(T("Envois d'ambiance (dB)", 'Ambience sends (dB)'), 'h2'),
          P(T("Pour chaque pièce, la quantité qui arrive sur les tranches OH, ROOM, FOK et HALL (0 dB = tel qu'enregistré, "
              "-inf = rien). C'est ici que se dose le niveau de la ride, des crashes, du clap, du stick et du tambourin, qui "
              "n'existent que dans ces micros. Une case grisée signifie que ce micro n'a pas capté la pièce.",
              "For each piece, how much reaches the OH, ROOM, FOK and HALL strips (0 dB = as recorded, -inf = none). This is "
              "where you set the level of the ride, crashes, clap, stick and tambourine, which only exist in these mics. A "
              "greyed cell means that mic did not capture the piece.")),
          P(T('Réglages par pièce', 'Per-piece settings'), 'h2')]
    s += [table([T('Réglage', 'Setting'), T('Rôle', 'Function')], [
        ['TUNE', T("accord ±2 demi-tons (tous les micros)", 'tuning ±2 semitones (all mics)')],
        ['DAMP', T("raccourcit la résonance, comme un gel sur la peau (0 % = naturel)", 'shortens the ring, like a gel on the head (0 % = natural)')],
        ['START', T("saute les premières ms du coup (attaque plus douce)", 'skips the first ms of the hit (softer attack)')],
        ['PROB', T("probabilité qu'un coup soit joué (100 % = toujours)", 'chance that a hit is played (100 % = always)')],
        ['VEL MIN / MAX', T("les coups hors de cette fenêtre de vélocité sont ignorés", 'hits outside this velocity window are ignored')]],
        [35, 145]), PageBreak()]
    s += [P('MAPPING', 'h1'), shot('mapping', T('Page MAPPING.', 'MAPPING page.'))]
    s += B([T("<b>LEARN</b> à côté d'une articulation : cliquez puis frappez le pad ; <b>LEARN ALL</b> : les articulations "
              "défilent une à une, frappez chaque pad dans l'ordre ;",
              '<b>LEARN</b> next to an articulation: click, then hit the pad; <b>LEARN ALL</b>: the articulations come one after '
              'another, hit each pad in turn;'),
            T("<b>NOTE 1 / NOTE 2</b> : deux notes par articulation (deux pads, ou un pad et une touche du clavier). LEARN met la nouvelle note en NOTE 1 et fait passer l'ancienne en NOTE 2 ; une note ne joue qu'une articulation ;",
              '<b>NOTE 1 / NOTE 2</b>: two notes per articulation (two pads, or a pad and a keyboard key). LEARN puts the new note in NOTE 1 and moves the previous one to NOTE 2; a note plays only one articulation;'),
            T('clic sur une case de note : saisie au clavier du numéro (ex. <i>36</i>), « - » pour la vider ; Échap arrête le LEARN ;',
              'click a note box: type the number (e.g. <i>36</i>), "-" to clear it; Esc stops LEARN;'),
            T("clic sur le nom d'une articulation : elle est jouée (pré-écoute) ;", 'click an articulation name: it is played (preview);'),
            T("<b>GM + EXTRAS</b> : carte par défaut (General MIDI + articulations hors GM sur les notes 21 à 34) ; "
              "<b>GM ONLY</b> : General MIDI seul ; <b>CLEAR</b> : tout effacer ;",
              '<b>GM + EXTRAS</b>: default map (General MIDI + non-GM articulations on notes 21 to 34); <b>GM ONLY</b>: General '
              'MIDI only; <b>CLEAR</b>: clear everything;'),
            T("<b>VEL</b> : les rimshots de la caisse claire et des toms n'ont pas de note, ils sont joués au-dessus d'une "
              "vélocité (116 par défaut, réglable en page ENGINE) ;",
              '<b>VEL</b>: the snare and tom rimshots have no note of their own, they play above a velocity (116 by default, '
              'set on the ENGINE page);'),
            T("<b>importer</b> : glissez un fichier .txt de noms de notes sur la page (lignes du type <i>36 Kick</i>) ; "
              "les noms courants sont reconnus.",
              '<b>import</b>: drop a note-name .txt file on the page (lines like <i>36 Kick</i>); common names are recognised.')])
    s += [P(T('Enregistrer et charger une carte', 'Saving and loading a map'), 'h2'),
          P(T("Un JSFX ne peut pas écrire de fichier : l'enregistrement passe par l'action <b>RM68sDrums - Save map</b>. "
              "Laissez la fenêtre du plug-in ouverte, lancez l'action, choisissez un emplacement (1 à 8) et un nom. La carte "
              "est écrite dans <i>Data/RM68sDrums/Maps/MapN.txt</i>, au format des noms de notes de REAPER : l'éditeur "
              "MIDI peut aussi la charger. Les boutons <b>LOAD 1-8</b> la rechargent.",
              "A JSFX cannot write files, so saving goes through the <b>RM68sDrums - Save map</b> action. Keep the plug-in "
              "window open, run the action, choose a slot (1 to 8) and a name. The map is written to "
              "<i>Data/RM68sDrums/Maps/MapN.txt</i>, in REAPER's note-name format: the MIDI editor can load it too. The "
              "<b>LOAD 1-8</b> buttons load it back.")),
          P(T("La carte en cours est enregistrée avec le projet. Les presets d'usine contiennent la carte par défaut : "
              "charger un preset remet cette carte.",
              "The current map is saved with the project. The factory presets hold the default map: loading a preset "
              "restores that map.")),
          PageBreak()]
    s += [P('ENGINE', 'h1'), shot('engine', T('Page ENGINE.', 'ENGINE page.')),
          P(T('Hi-hat CC4', 'Hi-hat CC4'), 'h2')]
    s += B([T("<b>FOLLOW</b> : les notes de hi-hat suivent la position de la pédale (CC4) : très fermé = Tight, puis Close, "
              "Open 1 à Open 5 à mesure qu'elle s'ouvre ;",
              '<b>FOLLOW</b>: hi-hat notes follow the pedal position (CC4): fully closed = Tight, then Close, Open 1 to Open 5 '
              'as it opens;'),
            T('<b>INVERT</b> : pour les pédales qui envoient 127 ouverte ;', '<b>INVERT</b>: for pedals that send 127 when open;'),
            T("<b>PEDAL</b> : la pédale joue elle-même le bruit de pédale (fermeture rapide) et le ching (ouverture) ;",
              '<b>PEDAL</b>: the pedal itself plays the pedal chick (fast close) and the ching (opening);'),
            T("<b>CALIB</b> : cliquez CALIB, fermez complètement la pédale, cliquez ; ouvrez-la complètement, cliquez. Les "
              "valeurs de votre pédale sont mémorisées.",
              '<b>CALIB</b>: click CALIB, close the pedal fully, click; open it fully, click. Your pedal values are stored.')])
    s += [P(T("Un hi-hat qui se ferme coupe l'open en cours, comme sur une vraie paire de cymbales.",
              'Closing the hi-hat cuts the open one still ringing, as on a real pair of cymbals.')),
          P(T('Dynamique et aléatoire', 'Dynamics and randomness'), 'h2'),
          table([T('Réglage', 'Setting'), T('Défaut', 'Default'), T('Rôle', 'Function')], [
            ['VELOCITY CURVE', '0.43', T('plus bas = vélocités moyennes plus fortes', 'lower = louder medium velocities')],
            ['RIMSHOT FROM VEL', '116', T('vélocité à partir de laquelle caisse claire et toms jouent en rimshot (128 = jamais)', 'velocity from which snare and toms play rimshots (128 = never)')],
            ['FATIGUE', '50 %', T('les coups rapides répétés sur une pièce sont un peu plus doux', 'fast repeated hits on a piece get slightly softer')],
            ['RETRIGGER DAMP', '3 %', T("un nouveau coup sur un fût étouffe celui qui résonne, selon sa force (0 % = aucun)", 'a new hit on a shell damps the one still ringing, by its strength (0 % = none)')],
            ['VOLUME', '1.5 dB', T('variation aléatoire du niveau à chaque coup', 'random level change on every hit')],
            ['PITCH', '20 ct', T('variation aléatoire de hauteur', 'random pitch change')],
            ['TONE', '25 %', T('coups aléatoirement plus sombres (0 % = arrêt)', 'randomly darker hits (0 % = off)')],
            ['TRANSIENT', '6 %', T('attaque aléatoirement plus douce, moins sur les coups faibles', 'randomly softer attack, less on soft hits')]],
            [38, 22, 120]),
          P('MIDI', 'h2')]
    s += B([T('<b>THRU</b> : tout le MIDI passe ;', '<b>THRU</b>: all MIDI is passed on;'),
            T('<b>EAT ALL</b> : rien ne passe ;', '<b>EAT ALL</b>: nothing is passed on;'),
            T('<b>EAT PLAYED</b> : tout passe sauf les notes du kit ;', "<b>EAT PLAYED</b>: everything except the kit's notes;"),
            T('<b>EAT SELECTED</b> : tout passe sauf les notes des pièces allumées dans la liste qui apparaît.',
              '<b>EAT SELECTED</b>: everything except the notes of the pieces lit in the list that appears.')])
    s += [PageBreak(), P(T('Comment fonctionne le moteur', 'How the engine works'), 'h1')]
    s += B([T("<b>Couches dynamiques</b> : le moteur prend les couches proches du niveau visé (2,5 dB), en tire une au "
              "hasard, jamais l'une des deux dernières jouées, puis corrige le niveau exact. Les variantes « robin » de la "
              "caisse claire font partie de ces couches.",
              '<b>Dynamic layers</b>: the engine takes the layers close to the target level (2.5 dB), picks one at random, '
              'never one of the last two played, then corrects the exact level. The snare "robin" variations are part of '
              'these layers.'),
            T("<b>Round robins</b> : quand les échantillons d'une articulation ont tous à peu près la même force (rimshots), "
              "ils tournent simplement.",
              '<b>Round robins</b>: when the samples of an articulation all have about the same strength (rimshots), they '
              'simply rotate.'),
            T("<b>Fûts</b> : un nouveau coup étouffe le Dry et les OH du coup précédent selon sa force ; la room, le FOK "
              "et le hall continuent leur queue. Jusqu'à 8 voix par fût.",
              '<b>Shells</b>: a new hit damps the Dry and OH of the previous one by its strength; the room, FOK and hall '
              'keep their tail. Up to 8 voices per shell.'),
            T("<b>Cymbales</b> : les voix précédentes baissent d'environ 4 dB et continuent à sonner.",
              '<b>Cymbals</b>: earlier voices drop by about 4 dB and keep ringing.'),
            T("<b>Chokes</b> : la cymbale est arrêtée en 80 ms, par sa note de choke ou par l'aftertouch polyphonique sur sa "
              "note (comme sur les batteries électroniques).",
              '<b>Chokes</b>: the cymbal is stopped within 80 ms, by its choke note or by polyphonic aftertouch on its note '
              '(as on electronic kits).')])
    s += [P(T('Carte des notes par défaut (GM + extras)', 'Default note map (GM + extras)'), 'h1'),
          table([T('Pièce', 'Piece'), T('Notes', 'Notes')], [
            ['Kick', '35, 36'],
            ['Snare', T('38 et 40 (rimshot dès vél. 116), 37 Side Stick', '38 and 40 (rimshot from vel. 116), 37 Side Stick')],
            ['Toms', T('47/48/50 Tom 1, 41/43/45 Tom 2 (rimshot dès vél. 116) ; cercle seul : 21 Tom 1, 22 Tom 2',
                       '47/48/50 Tom 1, 41/43/45 Tom 2 (rimshot from vel. 116); rim only: 21 Tom 1, 22 Tom 2')],
            ['Hi-hat', '42 Close, 44 Pedal, 46 Open 4, 25 Tight, 26-28 Open 1-3, 29 Open 5, 30 Ching'],
            ['Ride', '51 Tip, 53 Bell, 59 Crash'],
            [T('Cymbales', 'Cymbals'), T('49 Crash 1, 57 Crash 2, 52 Crash 3 ; chokes : 32-34',
                                         '49 Crash 1, 57 Crash 2, 52 Crash 3; chokes: 32-34')],
            ['Percussions', T('39 Clap, 31 Stick, 54 Tambourin, 23 Tambourin secoué',
                              '39 Clap, 31 Stick, 54 Tambourine, 23 Tambourine shake')]],
            [30, 150]),
          Spacer(1, 6 * mm),
          box(T('À NE PAS OUBLIER', "DON'T FORGET"),
              T(f"Sans ReaPack, installez les paquets un par un : le plug-in, puis les {NPKG} paquets Samples. Le kit occupe environ "
                "490 Mo en mémoire par instance : une seule instance suffit pour toute la batterie. Pour enregistrer une carte, "
                "la fenêtre de RM68sDrums doit être ouverte quand vous lancez l'action « Save map ».",
                f'Without ReaPack, install the packages one by one: the plug-in, then the {NPKG} Samples packages. The kit takes about '
                '490 MB of memory per instance: one instance is enough for the whole kit. To save a map, the RM68sDrums '
                'window must be open when you run the "Save map" action.')),
          Spacer(1, 8 * mm), P('ReNo Mellow', 'sub'),
          P(T('Samples RM68sDrums © 2026 ReNo Mellow. Tous droits réservés.',
              'Samples RM68sDrums © 2026 ReNo Mellow. All rights reserved.'), 'cap')]
    doc.build(s)
    print(out)

for l in ('fr', 'en'): build(l)
