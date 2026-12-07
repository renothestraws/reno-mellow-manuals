# Manuel RMsamaraDrums 1.1 (FR / EN) - ReNo Mellow
import sys, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Image,
                                Table, TableStyle, PageBreak, KeepTogether)

HERE = os.path.dirname(os.path.abspath(__file__))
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
    return KeepTogether([Image(os.path.join(HERE, f'samara_{name}.png'), width=w, height=w * 1120 / 2480), P(cap, 'cap')])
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
    out = os.path.join(HERE, f"RMsamaraDrums_{'manuel_FR' if F else 'manual_EN'}.pdf")
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm, topMargin=16 * mm, bottomMargin=16 * mm,
                          title='RMsamaraDrums 1.1 - ' + T('Manuel', 'Manual'), author='ReNo Mellow')
    def deco(c, d):
        c.saveState(); c.setStrokeColor(ACC); c.setLineWidth(1.2); c.line(15 * mm, 287 * mm, 195 * mm, 287 * mm)
        c.setFont('Helvetica', 8); c.setFillColor(GREY)
        c.drawString(15 * mm, 10 * mm, 'RMsamaraDrums 1.3 - ReNo Mellow')
        c.drawRightString(195 * mm, 10 * mm, f"{T('Page', 'Page')} {d.page}"); c.restoreState()
    doc.addPageTemplates([PageTemplate('p', [Frame(15 * mm, 16 * mm, 180 * mm, 265 * mm, id='f')], onPage=deco)])
    s = []
    # --- couverture / intro
    s += [Spacer(1, 6 * mm), P('RMsamaraDrums', 'title'),
          P(T('Batterie virtuelle JSFX pour REAPER - version 1.3 - ReNo Mellow',
              'Virtual drum kit JSFX for REAPER - version 1.3 - ReNo Mellow'), 'sub'),
          shot('mixer', T('Page MIXER (thème vert par défaut).', 'MIXER page (green theme by default).')),
          P(T('Présentation', 'Overview'), 'h1'),
          P(T("RMsamaraDrums est une batterie virtuelle construite autour d'<b>un seul kit</b>, enregistré avec soin plutôt "
              "qu'une banque de sons interchangeables. Chaque coup est joué à partir d'échantillons à 10 canaux : un micro "
              "direct (<b>Dry</b>) par pièce, les <b>overheads</b>, deux <b>rooms</b> (Room Shell pour les fûts, Room Cymbals pour les cymbales) et une <b>chamber</b>. Le moteur choisit "
              "la couche selon la force du coup, évite de répéter le même échantillon et fait réagir chaque pièce comme un "
              "vrai fût ou une vraie cymbale : c'est la fin de l'effet « mitraillette ».",
              "RMsamaraDrums is a virtual drum kit built around <b>one single kit</b>, carefully recorded, rather than a bank "
              "of interchangeable sounds. Every hit is played from 10-channel samples: a close mic (<b>Dry</b>) per piece, the "
              "<b>overheads</b>, two <b>rooms</b> (Room Shell for the shells, Room Cymbals for the cymbals) and a <b>chamber</b>. The engine picks the layer from the strength of the hit, "
              "avoids repeating the same sample and makes each piece behave like a real shell or cymbal: no more "
              "machine-gun effect.")),
          P(T("Le mixeur interne n'a aucun effet : il dose, place et répartit les sons. Chaque tranche peut sortir sur "
              "sa propre paire de sorties pour être traitée dans REAPER avec vos plug-ins.",
              "The internal mixer has no effects: it balances, pans and routes. Every strip can feed its own output so "
              "you can process it in REAPER with your own plug-ins.")),
          P(T('Le kit', 'The kit'), 'h2'),
          P(T('Kick, Snare, 4 toms (Tom A = le plus aigu, Tom C et Tom D sont deux toms basse, un à gauche, un à droite), '
              'Hi-hat, Ride, Crash 1, Crash 2, China et Splash : 32 articulations au total.',
              'Kick, Snare, 4 toms (Tom A = highest, Tom C and Tom D are two floor toms, one left, one right), Hi-hat, Ride, '
              'Crash 1, Crash 2, China and Splash: 32 articulations in total.')),
          PageBreak()]
    # --- installation
    s += [P(T('Installation', 'Installation'), 'h1'),
          P(T("Glissez le fichier <b>RMsamaraDrums.ReaperPkg</b> dans la fenêtre de REAPER. Le paquet installe :",
              "Drag the <b>RMsamaraDrums.ReaperPkg</b> file into the REAPER window. The package installs:"))]
    s += B([T('le plug-in : <i>Effects/reno-mellow/Instruments/RMsamaraDrums.jsfx</i> ;', 'the plug-in: <i>Effects/reno-mellow/Instruments/RMsamaraDrums.jsfx</i>;'),
            T("le kit : <i>Data/RMsamaraDrums/</i> (index <i>RMsamaraDrums_kit.txt</i> et les échantillons WAV) ;",
              'the kit: <i>Data/RMsamaraDrums/</i> (index <i>RMsamaraDrums_kit.txt</i> and the WAV samples);'),
            T("la carte de noms de notes <i>RMsamaraDrums.txt</i> (à charger dans l'éditeur MIDI : Notes > Note names > Load) ;",
              'the note-name map <i>RMsamaraDrums.txt</i> (load it in the MIDI editor: Notes > Note names > Load);'),
            T("l'action <b>RMsamaraDrums - Save map</b> (liste des actions).", 'the <b>RMsamaraDrums - Save map</b> action (Actions list).')])
    s += [P(T("Insérez ensuite <b>RMsamaraDrums</b> sur une piste MIDI (catégorie Instruments). Le kit se charge en arrière-plan "
              "quelques secondes ; l'en-tête affiche <b>KIT LOADED 450 MB</b> une fois terminé. Si un fichier manque, "
              "l'en-tête affiche son nom (MISSING …) ; si l'index ne peut pas être lu : KIT INDEX UNREADABLE.",
              "Then insert <b>RMsamaraDrums</b> on a MIDI track (Instruments category). The kit loads in the background in a few "
              "seconds; the header shows <b>KIT LOADED 450 MB</b> when done. If a file is missing, the header shows its name "
              "(MISSING …); if the index cannot be read: KIT INDEX UNREADABLE.")),
          P(T('Sorties multiples', 'Multiple outputs'), 'h2'),
          P(T("Le plug-in a 26 sorties. Pour les utiliser, ouvrez le bouton de routage de la piste, augmentez le nombre de "
              "canaux de la piste (26) et envoyez chaque paire vers une piste de destination, ou utilisez les pins du plug-in.",
              "The plug-in has 26 outputs. To use them, open the track routing button, raise the number of track channels "
              "(26) and send each pair to a destination track, or use the plug-in pins."))]
    s += [table([T('Sorties', 'Outputs'), T('Contenu', 'Content')], [
        ['1-2', T('Main (mixage stéréo)', 'Main (stereo mix)')],
        ['3-10', T('Kick, Snare, Tom A, Tom B, Tom C, Tom D, Hi-hat, Ride (mono, Dry)', 'Kick, Snare, Tom A, Tom B, Tom C, Tom D, Hi-hat, Ride (mono, Dry)')],
        ['11-18', T('Crash 1, Crash 2, China, Splash (stéréo, Dry)', 'Crash 1, Crash 2, China, Splash (stereo, Dry)')],
        ['19-26', T('OH, Room Shell, Room Cymbals, Chamber (stéréo)', 'OH, Room Shell, Room Cymbals, Chamber (stereo)')]], [30, 150]),
          Spacer(1, 4 * mm),
          P(T('Utilisation de la souris et du clavier', 'Mouse and keyboard'), 'h2')]
    s += B([T('glisser verticalement : changer une valeur ; <b>Shift</b> : réglage fin ; molette : pas à pas ;',
              'vertical drag: change a value; <b>Shift</b>: fine; mouse wheel: step by step;'),
            T('<b>Ctrl-clic</b> (Cmd-clic) : valeur par défaut ;', '<b>Ctrl-click</b> (Cmd-click): default value;'),
            T("clic sur une valeur (ou double-clic sur un fader) : saisie au clavier, Entrée pour valider, Échap pour annuler "
              "(ex. <i>-3,5</i>, <i>L30</i>, <i>R25</i>, <i>C</i>) ;",
              'click a value (or double-click a fader): type it, Enter to confirm, Esc to cancel (e.g. <i>-3.5</i>, <i>L30</i>, '
              '<i>R25</i>, <i>C</i>);'),
            T('double-clic sur le nom <b>RMsamaraDrums</b> : bascule vert / orange ;', 'double-click the <b>RMsamaraDrums</b> name: green / orange theme;'),
            T('tirer le coin de la fenêtre flottante : agrandir ou réduire la façade.', 'drag the corner of the floating window: resize the panel.')])
    s += [P(T("Sous les onglets, une rangée de témoins s'allume pour chaque pièce jouée ; à droite, <b>CC4</b> affiche la "
              "position de la pédale de hi-hat reçue.",
              "Under the tabs, a row of lights shows each piece being played; on the right, <b>CC4</b> shows the hi-hat pedal "
              "position received.")),
          PageBreak()]
    # --- MIXER
    s += [P('MIXER', 'h1'), shot('mixer', T('Page MIXER.', 'MIXER page.')),
          P(T("16 tranches + Master : 12 pièces (Dry), puis OH, Room Shell, Room Cymbals et Chamber. De haut en bas :",
              "16 strips + Master: 12 pieces (Dry), then OH, Room Shell, Room Cymbals and Chamber. From top to bottom:"))]
    s += B([T('<b>témoin</b> : la tranche joue ;', '<b>light</b>: the strip is playing;'),
            T('<b>pan</b> : panoramique à puissance constante pour les tranches mono, balance pour les tranches stéréo ;',
              '<b>pan</b>: constant-power pan for mono strips, balance for stereo strips;'),
            T('<b>M</b> mute, <b>S</b> solo, <b>Ø</b> inversion de polarité ;', '<b>M</b> mute, <b>S</b> solo, <b>Ø</b> polarity invert;'),
            T("<b>routage</b> (clic pour changer) : <b>MAIN</b> (dans le mixage 1-2), <b>DIRECT</b> (uniquement sur sa sortie), "
              "<b>MAIN+DIR</b> (les deux) ;",
              '<b>routing</b> (click to change): <b>MAIN</b> (in the 1-2 mix), <b>DIRECT</b> (its own output only), '
              '<b>MAIN+DIR</b> (both);'),
            T('<b>fader</b> de -60 à +12 dB et crête-mètre ; valeur en dB en bas.', '<b>fader</b> from -60 to +12 dB with peak meter; dB value at the bottom.')])
    s += [P(T("Valeurs par défaut : tous les faders à 0 dB sauf Hi-hat -3, Ride -4,5, Crash 1 et Crash 2 -3 ; Tom A L31, "
              "Tom B R27, Tom C L68, Tom D R68, Hi-hat L60, Ride R33.",
              'Defaults: every fader at 0 dB except Hi-hat -3, Ride -4.5, Crash 1 and Crash 2 -3; Tom A L31, Tom B R27, '
              'Tom C L68, Tom D R68, Hi-hat L60, Ride R33.')),
          box(T('Sortie directe', 'Direct output'),
              T("Une sortie directe contient le Dry de la pièce après fader, polarité et mute. Les micros d'ambiance "
                "(OH, rooms, chamber) ont leurs propres tranches.",
                "A direct output carries the piece's Dry after fader, polarity and mute. The ambience mics (OH, rooms, "
                "chamber) have their own strips.")),
          PageBreak()]
    # --- KIT
    s += [P('KIT', 'h1'), shot('kit', T('Page KIT.', 'KIT page.')),
          P(T("Un clic sur le nom d'une pièce la fait jouer (pré-écoute), avec les réglages actuels du mixeur.", 'Click a piece name to hear it (preview), with the current mixer settings.')),
          P(T('Envois d\'ambiance (dB)', 'Ambience sends (dB)'), 'h2'),
          P(T("Pour chaque pièce, la quantité qui arrive sur les tranches OH, ROOM et CHAMBER (0 dB = tel qu'enregistré, "
              "-inf = rien). La colonne ROOM alimente la tranche Room Shell pour les fûts et la tranche Room Cymbals pour les "
              "cymbales (marquées « C »). Une case grisée signifie que ce micro n'a pas capté la pièce (la Chamber ne porte que les fûts).",
              "For each piece, how much reaches the OH, ROOM and CHAMBER strips (0 dB = as recorded, -inf = none). The ROOM "
              "column feeds the Room Shell strip for the shells and the Room Cymbals strip for the cymbals (marked \"C\"). A greyed cell "
              "means that mic did not capture the piece (the Chamber only carries the shells).")),
          P(T('Réglages par pièce', 'Per-piece settings'), 'h2')]
    s += [table([T('Réglage', 'Setting'), T('Rôle', 'Function')], [
        ['TUNE', T("accord ±2 demi-tons (tous les micros)", 'tuning ±2 semitones (all mics)')],
        ['DAMP', T("raccourcit la résonance, comme un gel sur la peau (0 % = naturel)", 'shortens the ring, like a gel on the head (0 % = natural)')],
        ['START', T("saute les premières ms du coup (attaque plus douce)", 'skips the first ms of the hit (softer attack)')],
        ['PROB', T("probabilité qu'un coup soit joué (100 % = toujours)", 'chance that a hit is played (100 % = always)')],
        ['VEL MIN / MAX', T("les coups hors de cette fenêtre de vélocité sont ignorés", 'hits outside this velocity window are ignored')]],
        [35, 145]), PageBreak()]
    # --- MAPPING
    s += [P('MAPPING', 'h1'), shot('mapping', T('Page MAPPING.', 'MAPPING page.'))]
    s += B([T('<b>LEARN</b> à côté d\'une articulation : cliquez puis frappez le pad ; <b>LEARN ALL</b> : les articulations '
              'défilent une à une, frappez chaque pad dans l\'ordre ;',
              '<b>LEARN</b> next to an articulation: click, then hit the pad; <b>LEARN ALL</b>: the articulations come one after '
              'another, hit each pad in turn;'),
            T("<b>NOTE 1 / NOTE 2</b> : deux notes par articulation (deux pads, ou un pad et une touche du clavier). LEARN met la nouvelle note en NOTE 1 et fait passer l'ancienne en NOTE 2 ; une note ne joue qu'une articulation ;",
              '<b>NOTE 1 / NOTE 2</b>: two notes per articulation (two pads, or a pad and a keyboard key). LEARN puts the new note in NOTE 1 and moves the previous one to NOTE 2; a note plays only one articulation;'),
            T('clic sur une case de note : saisie au clavier du numéro (ex. <i>36</i>), « - » pour la vider ; Échap arrête le LEARN ;',
              'click a note box: type the number (e.g. <i>36</i>), "-" to clear it; Esc stops LEARN;'),
            T("clic sur le nom d'une articulation : elle est jouée (pré-écoute) ;", 'click an articulation name: it is played (preview);'),
            T('<b>DEFAULT MAP</b> : carte d\'origine ; <b>GM MAP</b> : carte General MIDI ; <b>CLEAR</b> : tout effacer ;',
              '<b>DEFAULT MAP</b>: original map; <b>GM MAP</b>: General MIDI map; <b>CLEAR</b>: clear everything;'),
            T("<b>VEL</b> : les rimshots de la caisse claire et des toms ne sont pas sur une note, ils sont joués au-dessus "
              "d'une vélocité (116 par défaut, réglable en page ENGINE) ;",
              '<b>VEL</b>: the snare and tom rimshots have no note of their own, they play above a velocity (116 by default, '
              'set on the ENGINE page);'),
            T("<b>importer</b> : glissez un fichier .txt de noms de notes sur la page (lignes du type <i>36 Kick R</i>) ; "
              "les noms courants sont reconnus.",
              '<b>import</b>: drop a note-name .txt file on the page (lines like <i>36 Kick R</i>); common names are recognised.')])
    s += [P(T('Enregistrer et charger une carte', 'Saving and loading a map'), 'h2'),
          P(T("Un JSFX ne peut pas écrire de fichier : l'enregistrement passe par l'action <b>RMsamaraDrums - Save map</b>. "
              "Laissez la fenêtre du plug-in ouverte, lancez l'action, choisissez un emplacement (1 à 8) et un nom. La carte "
              "est écrite dans <i>Data/RMsamaraDrums/Maps/MapN.txt</i>, au format des noms de notes de REAPER : l'éditeur "
              "MIDI peut aussi la charger. Les boutons <b>LOAD 1-8</b> la rechargent.",
              "A JSFX cannot write files, so saving goes through the <b>RMsamaraDrums - Save map</b> action. Keep the plug-in "
              "window open, run the action, choose a slot (1 to 8) and a name. The map is written to "
              "<i>Data/RMsamaraDrums/Maps/MapN.txt</i>, in REAPER's note-name format: the MIDI editor can load it too. The "
              "<b>LOAD 1-8</b> buttons load it back.")),
          P(T('La carte en cours est enregistrée avec le projet.', 'The current map is saved with the project.')),
          PageBreak()]
    # --- ENGINE
    s += [P('ENGINE', 'h1'), shot('engine', T('Page ENGINE.', 'ENGINE page.')),
          P(T('Hi-hat CC4', 'Hi-hat CC4'), 'h2')]
    s += B([T("<b>FOLLOW</b> : les notes de hi-hat suivent la position de la pédale (CC4) : très fermé = Tight, puis Close, "
              "Open 0, 1, 2, 3 à mesure qu'elle s'ouvre ;",
              '<b>FOLLOW</b>: hi-hat notes follow the pedal position (CC4): fully closed = Tight, then Close, Open 0, 1, 2, 3 as '
              'it opens;'),
            T('<b>INVERT</b> : pour les pédales qui envoient 127 fermée ;', '<b>INVERT</b>: for pedals that send 127 when closed;'),
            T("<b>PEDAL</b> : la pédale joue elle-même le chick (fermeture rapide) et le ching (ouverture) ;",
              '<b>PEDAL</b>: the pedal itself plays the chick (fast close) and the ching (opening);'),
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
            ['VOLUME', '3.0 dB', T('variation aléatoire du niveau à chaque coup', 'random level change on every hit')],
            ['PITCH', '30 ct', T('variation aléatoire de hauteur', 'random pitch change')],
            ['TONE', '38 %', T('coups aléatoirement plus sombres (0 % = arrêt)', 'randomly darker hits (0 % = off)')],
            ['TRANSIENT', '10 %', T('attaque aléatoirement plus douce, moins sur les coups faibles', 'randomly softer attack, less on soft hits')]],
            [38, 22, 120]),
          P(T('MIDI', 'MIDI'), 'h2')]
    s += B([T('<b>THRU</b> : tout le MIDI passe ;', '<b>THRU</b>: all MIDI is passed on;'),
            T('<b>EAT ALL</b> : rien ne passe ;', '<b>EAT ALL</b>: nothing is passed on;'),
            T('<b>EAT PLAYED</b> : tout passe sauf les notes du kit ;', "<b>EAT PLAYED</b>: everything except the kit's notes;"),
            T('<b>EAT SELECTED</b> : tout passe sauf les notes des pièces allumées dans la liste qui apparaît.',
              '<b>EAT SELECTED</b>: everything except the notes of the pieces lit in the list that appears.')])
    s += [PageBreak(), P(T('Comment fonctionne le moteur', 'How the engine works'), 'h1')]
    s += B([T("<b>Couches dynamiques</b> : le moteur prend les couches proches du niveau visé (2,5 dB), en tire une au "
              "hasard, jamais l'une des deux dernières jouées, puis corrige le niveau exact.",
              '<b>Dynamic layers</b>: the engine takes the layers close to the target level (2.5 dB), picks one at random, '
              'never one of the last two played, then corrects the exact level.'),
            T("<b>Round robins</b> : quand les échantillons d'une articulation ont tous à peu près la même force, ils "
              "tournent simplement.",
              '<b>Round robins</b>: when the samples of an articulation all have about the same strength, they simply rotate.'),
            T("<b>Fûts</b> : un nouveau coup étouffe le Dry et les OH du coup précédent selon sa force ; les rooms et la "
              "chamber continuent leur queue de réverbération. Jusqu'à 8 voix par fût.",
              '<b>Shells</b>: a new hit damps the Dry and OH of the previous one by its strength; the rooms and the chamber '
              'keep their reverb tail. Up to 8 voices per shell.'),
            T('<b>Cymbales</b> : les voix précédentes baissent d\'environ 4 dB et continuent à sonner.',
              '<b>Cymbals</b>: earlier voices drop by about 4 dB and keep ringing.'),
            T('<b>Chokes</b> : la cymbale est arrêtée en 80 ms.', '<b>Chokes</b>: the cymbal is stopped within 80 ms.')])
    s += [P(T('Carte des notes par défaut', 'Default note map'), 'h1'),
          table([T('Pièce', 'Piece'), T('Notes', 'Notes')], [
            ['Kick', '36 Kick R, 35 Kick L'],
            ['Snare', T('38 (rimshot dès vél. 116), 39 X-stick', '38 (rimshot from vel. 116), 39 X-stick')],
            ['Toms', T('40 Tom A, 41 Tom B, 42 Tom C, 43 Tom D (rimshot dès vél. 116)', '40 Tom A, 41 Tom B, 42 Tom C, 43 Tom D (rimshot from vel. 116)')],
            ['Hi-hat', '46 Tight, 47 Close, 48-51 Open 0-3, 44 Pedal Chick, 45 Pedal Ching'],
            ['Ride', '52 Tip, 53 Bell, 54 Crash'],
            [T('Cymbales', 'Cymbals'), '55/56 Crash 1 + Choke, 57/58 Crash 2 + Choke, 59/60 China + Choke, 61/62 Splash + Choke']],
            [30, 150]),
          Spacer(1, 6 * mm),
          box(T('À NE PAS OUBLIER', "DON'T FORGET"),
              T("Le kit occupe environ 450 Mo en mémoire par instance du plug-in : une seule instance suffit pour toute la "
                "batterie. Pour enregistrer une carte, la fenêtre de RMsamaraDrums doit être ouverte quand vous lancez "
                "l'action « Save map ».",
                'The kit takes about 450 MB of memory per plug-in instance: one instance is enough for the whole kit. To save '
                'a map, the RMsamaraDrums window must be open when you run the "Save map" action.')),
          Spacer(1, 8 * mm), P('ReNo Mellow', 'sub'),
          P(T('Samples RMsamaraDrums © 2026 ReNo Mellow. Tous droits réservés.',
              'Samples RMsamaraDrums © 2026 ReNo Mellow. All rights reserved.'), 'cap')]
    doc.build(s)
    print(out)

for l in ('fr', 'en'): build(l)
