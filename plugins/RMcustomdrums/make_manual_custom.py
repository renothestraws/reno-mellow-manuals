# Manuel RMcustomdrums 1.1.2 + RM custom kit Buddy (FR / EN) - ReNo Mellow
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
def shot(name, cap, w=180):
    w = w * mm
    fn = os.path.join(HERE, name + '.png')
    from PIL import Image as PI
    iw, ih = PI.open(fn).size
    return KeepTogether([Image(fn, width=w, height=w * ih / iw), P(cap, 'cap')])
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
    N = 'RMcustomdrums'
    out = os.path.join(HERE, f"{N}_{'manuel_FR' if F else 'manual_EN'}.pdf")
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm, topMargin=16 * mm, bottomMargin=16 * mm,
                          title=N + ' 1.1.2 - ' + T('Manuel', 'Manual'), author='ReNo Mellow')
    def deco(c, d):
        c.saveState(); c.setStrokeColor(ACC); c.setLineWidth(1.2); c.line(15 * mm, 287 * mm, 195 * mm, 287 * mm)
        c.setFont('Helvetica', 8); c.setFillColor(GREY)
        c.drawString(15 * mm, 10 * mm, N + ' 1.1.2 + RM custom kit Buddy - ReNo Mellow')
        c.drawRightString(195 * mm, 10 * mm, f"Page {d.page}"); c.restoreState()
    doc.addPageTemplates([PageTemplate('p', [Frame(15 * mm, 16 * mm, 180 * mm, 265 * mm, id='f')], onPage=deco)])
    s = []
    # ---------------------------------------------------------------- présentation
    s += [Spacer(1, 6 * mm), P(N, 'title'),
          P(T('Batterie virtuelle JSFX pour REAPER, sans samples : vos kits, construits avec RM custom kit Buddy - version 1.1.2 - ReNo Mellow',
              'Sample-free virtual drum kit JSFX for REAPER: your own kits, built with RM custom kit Buddy - version 1.1.2 - ReNo Mellow'), 'sub'),
          shot('cd_mixer', T('Page MIXER avec un kit construit par RM custom kit Buddy.', 'MIXER page with a kit built by RM custom kit Buddy.')),
          P(T('Présentation', 'Overview'), 'h1'),
          P(T("RMcustomdrums reprend le moteur de RM90sRockDrums (couches de vélocité, round robins, fin de l'effet "
              "« mitraillette », charleston au CC4, chokes, mixeur interne et sorties multiples), mais <b>sans aucun sample</b> : "
              "chaque utilisateur y charge <b>ses propres kits</b>.",
              "RMcustomdrums uses the RM90sRockDrums engine (velocity layers, round robins, no machine-gun effect, hi-hat on "
              "CC4, chokes, internal mixer and multiple outputs), but <b>without any sample</b>: every user loads <b>his own "
              "kits</b> into it.")),
          P(T("Un kit se fabrique dans REAPER avec l'action <b>RM custom kit Buddy</b>, à partir d'un simple enregistrement "
              "multipiste de batterie : une piste par micro, une région par articulation. Le script reconnaît le rôle des "
              "pistes, détecte chaque coup, mesure sa force, coupe les queues au bon endroit et écrit le kit, que "
              "RMcustomdrums affiche aussitôt dans sa liste.",
              "A kit is built inside REAPER with the <b>RM custom kit Buddy</b> action, from a plain multitrack drum recording: "
              "one track per mic, one region per articulation. The script recognises the role of each track, detects every "
              "hit, measures its strength, trims the tails at the right place and writes the kit, which RMcustomdrums shows "
              "in its list right away.")),
          table([T('Par kit', 'Per kit'), T('Maximum', 'Maximum')], [
              [T('Pièces (kick, caisse claire, toms, cymbales, percussions…)', 'Pieces (kick, snare, toms, cymbals, percussion…)'), '24'],
              [T('Articulations (centre, rimshot, open 2, choke…)', 'Articulations (center, rimshot, open 2, choke…)'), '128'],
              [T("Groupes d'ambiance (OH, rooms, chamber… mono ou stéréo)", 'Ambience groups (OH, rooms, chamber… mono or stereo)'), '8'],
              [T('Micros de proximité par pièce', 'Close mics per piece'), T('2 (deux mono ou une paire stéréo)', '2 (two mono or one stereo pair)')],
              [T('Couches par articulation', 'Layers per articulation'), T('128 (32 par défaut)', '128 (32 by default)')],
              [T('Sorties du plug-in', 'Plug-in outputs'), '64']], [130, 50]),
          PageBreak()]
    # ---------------------------------------------------------------- installation
    s += [P(T('Installation', 'Installation'), 'h1'),
          P(T("Glissez <b>RMcustomdrums.ReaperPkg</b> dans la fenêtre de REAPER (ou installez-le avec ReaPack depuis le dépôt "
              "ReNo Mellow). Il installe :",
              "Drag <b>RMcustomdrums.ReaperPkg</b> into the REAPER window (or install it with ReaPack from the ReNo Mellow "
              "repository). It installs:"))]
    s += B([T('le plug-in : <i>Effects/ReNo Mellow/Instruments/RMcustomdrums</i> (catégorie Instruments) ;',
              'the plug-in: <i>Effects/ReNo Mellow/Instruments/RMcustomdrums</i> (Instruments category);'),
            T("l'action <b>RM custom kit Buddy</b>, qui construit les kits ;", 'the <b>RM custom kit Buddy</b> action, which builds the kits;'),
            T("l'action <b>RMcustomdrums - Save map</b>, qui enregistre une carte MIDI ;", 'the <b>RMcustomdrums - Save map</b> action, which saves a MIDI map;'),
            T('la description du format des kits : <i>Data/RMcustomdrums/KIT_FORMAT.txt</i>.', 'the kit format description: <i>Data/RMcustomdrums/KIT_FORMAT.txt</i>.')])
    s += [P(T("Les kits sont rangés dans <i>REAPER/Data/RMcustomdrums/Kits/&lt;nom du kit&gt;/</i> : un fichier <i>kit.txt</i> et "
              "un fichier WAV par articulation. Pour partager un kit, copiez simplement son dossier dans le même dossier d'une "
              "autre installation, puis cliquez <b>RESCAN</b> dans le plug-in.",
              "Kits are stored in <i>REAPER/Data/RMcustomdrums/Kits/&lt;kit name&gt;/</i>: a <i>kit.txt</i> file and one WAV file "
              "per articulation. To share a kit, just copy its folder into the same folder of another installation, then click "
              "<b>RESCAN</b> in the plug-in.")),
          P(T('Le principe en quatre étapes', 'The four steps'), 'h2'),
          table(['', T('Étape', 'Step'), T('Où', 'Where')], [
              ['1', T('Enregistrer la batterie : une piste par micro, toutes sous un dossier', 'Record the drums: one track per mic, all under a folder'), 'REAPER'],
              ['2', T('Poser une région par articulation, nommée « Pièce - Articulation »', 'Add one region per articulation, named "Piece - Articulation"'), 'REAPER'],
              ['3', T('Vérifier les rôles, détecter les coups, construire le kit', 'Check the roles, detect the hits, build the kit'), 'RM custom kit Buddy'],
              ['4', T('Choisir le kit et jouer', 'Pick the kit and play'), 'RMcustomdrums']], [10, 120, 50]),
          PageBreak()]
    # ---------------------------------------------------------------- préparer l'enregistrement
    s += [P(T("1. Préparer l'enregistrement", '1. Preparing the recording'), 'h1'),
          P(T('Les pistes', 'Tracks'), 'h2'),
          P(T("Rangez toutes les pistes de micros sous <b>une piste dossier</b>. Le script devine le rôle de chaque piste d'après "
              "son nom ; vous pourrez le corriger d'un clic.",
              "Put all the mic tracks under <b>one folder track</b>. The script guesses the role of each track from its name; "
              "you can change it with one click.")),
          table([T('Nom de piste', 'Track name'), T('Rôle deviné', 'Guessed role')], [
              ['Kick In, Snare Top, Tom 1, HH', T('micro de proximité de la pièce du même nom (micro 1)', 'close mic of the piece with the same name (mic 1)')],
              ['Snare Bottom, Kick Out', T('second micro de la même pièce (micro 2, mélangé sur la même tranche)', 'second mic of the same piece (mic 2, mixed on the same strip)')],
              ['Crash L / Crash R', T('paire stéréo de proximité de la pièce Crash', 'stereo close pair of the Crash piece')],
              ['OH L / OH R', T("groupe d'ambiance stéréo « OH » (deux pistes mono)", 'stereo ambience group "OH" (two mono tracks)')],
              [T('Room (piste stéréo)', 'Room (stereo track)'), T("groupe d'ambiance stéréo « Room »", 'stereo ambience group "Room"')],
              ['Mono Room, Trash, Chamber…', T("groupe d'ambiance mono ou stéréo selon la piste", 'mono or stereo ambience group, by track')]], [55, 125]),
          P(T('Les régions', 'Regions'), 'h2'),
          P(T("Posez <b>une région par articulation</b> et nommez-la <b>Pièce - Articulation</b>. Le nom de la pièce fait le lien "
              "avec les micros de proximité ; le nom de l'articulation sert aussi à deviner son rôle.",
              "Add <b>one region per articulation</b> and name it <b>Piece - Articulation</b>. The piece name links it to the "
              "close mics; the articulation name is also used to guess its role."))]
    s += B([T('<i>Kick - Hit</i>, <i>Snare - Center</i>, <i>Snare - Rimshot</i>, <i>Snare - Side Stick</i>, <i>Tom 1 - Center</i> ;',
              '<i>Kick - Hit</i>, <i>Snare - Center</i>, <i>Snare - Rimshot</i>, <i>Snare - Side Stick</i>, <i>Tom 1 - Center</i>;'),
            T('<i>HH - Tight</i>, <i>HH - Closed</i>, <i>HH - Open 1</i>… <i>HH - Open 5</i>, <i>HH - Pedal</i>, <i>HH - Ching</i> ;',
              '<i>HH - Tight</i>, <i>HH - Closed</i>, <i>HH - Open 1</i>… <i>HH - Open 5</i>, <i>HH - Pedal</i>, <i>HH - Ching</i>;'),
            T('<i>Ride - Tip</i>, <i>Ride - Bell</i>, <i>Crash 1 - Hit</i>, <i>Crash 1 - Choke</i>, <i>Cowbell - Hit</i>…',
              '<i>Ride - Tip</i>, <i>Ride - Bell</i>, <i>Crash 1 - Hit</i>, <i>Crash 1 - Choke</i>, <i>Cowbell - Hit</i>…'),
            T('une région sans tiret (<i>Ride</i>) devient la pièce <i>Ride</i>, articulation <i>Hit</i>.',
              'a region without a dash (<i>Ride</i>) becomes the piece <i>Ride</i>, articulation <i>Hit</i>.')])
    s += [P(T('Jouer les coups', 'Playing the hits'), 'h2')]
    s += B([T('10 à 30 coups par région, du plus doux au plus fort (l\'ordre n\'a pas d\'importance : le script trie) ;',
              '10 to 30 hits per region, from soft to loud (the order does not matter: the script sorts them);'),
            T('laissez <b>chaque coup sonner jusqu\'au bout</b> avant le suivant (surtout les cymbales) ;',
              'let <b>each hit ring out</b> before the next one (cymbals above all);'),
            T('quelques coups de même force donnent des variantes (round robins) : le script les reconnaît (écart de niveau inférieur à 6 dB) ;',
              'a few hits of the same strength give variations (round robins): the script recognises them (level spread under 6 dB);'),
            T('évitez la saturation : les coups écrêtés sont signalés à l\'analyse.', 'avoid clipping: clipped hits are reported by the analysis.')])
    s += [box(T('Volumes', 'Volumes'),
              T("Le script lit l'audio des prises tel quel : le volume des items et des pistes n'est pas pris en compte. "
                "L'équilibre entre les micros se règle ensuite dans le mixeur de RMcustomdrums. Les items en mute sont ignorés.",
                "The script reads the take audio as it is: item and track volumes are not taken into account. The balance "
                "between the mics is set afterwards in the RMcustomdrums mixer. Muted items are ignored.")),
          PageBreak()]
    # ---------------------------------------------------------------- Kit Buddy
    s += [P(T('2. RM custom kit Buddy', '2. RM custom kit Buddy'), 'h1'),
          P(T("Sélectionnez la piste dossier (ou les pistes de micros), puis lancez l'action <b>RM custom kit Buddy</b> depuis la "
              "liste des actions. La fenêtre a quatre onglets, à suivre dans l'ordre. Tous les choix sont enregistrés avec le projet.",
              "Select the folder track (or the mic tracks), then run the <b>RM custom kit Buddy</b> action from the Actions list. "
              "The window has four tabs, to follow in order. Every choice is saved with the project.")),
          P(T('Onglet 1 - TRACKS', 'Tab 1 - TRACKS'), 'h2'),
          shot('kb_tracks', T("Rôle de chaque piste. Cliquez sur un rôle pour le changer.", 'Role of each track. Click a role to change it.'), 165),
          P(T("Le menu propose, pour chaque pièce, <b>Mic 1</b>, <b>Mic 2</b> (second micro mono), <b>Left / Right</b> d'une paire ou "
              "<b>Stereo</b> ; pour l'ambiance, un groupe existant ou <b>new group</b> ; ou <b>Ignore</b>. "
              "<b>USE SELECTED FOLDER / TRACKS</b> relit la sélection de REAPER.",
              "For each piece, the menu offers <b>Mic 1</b>, <b>Mic 2</b> (second mono mic), <b>Left / Right</b> of a pair or "
              "<b>Stereo</b>; for ambience, an existing group or <b>new group</b>; or <b>Ignore</b>. "
              "<b>USE SELECTED FOLDER / TRACKS</b> reads the REAPER selection again.")),
          PageBreak(),
          P(T('Onglet 2 - REGIONS', 'Tab 2 - REGIONS'), 'h2'),
          shot('kb_regions', T('Une ligne par articulation : type de pièce, rôle, note MIDI, nombre de coups.',
                               'One row per articulation: piece type, role, MIDI note, number of hits.'), 165)]
    s += [table([T('Colonne', 'Column'), T('Choix', 'Choices')], [
        [T('Type de pièce', 'Piece type'), T("<b>Shell</b> (fût : un nouveau coup étouffe le précédent), <b>Cymbal</b> (peut être étouffée par un choke), "
                                             "<b>Hi-hat</b> (zones au CC4, pédale)",
                                             '<b>Shell</b> (a new hit damps the previous one), <b>Cymbal</b> (can be choked), <b>Hi-hat</b> (CC4 zones, pedal)')],
        [T('Rôle', 'Role'), T("<b>Normal</b> ; <b>Choke</b> (arrête la cymbale) ; charleston : <b>HH tight</b>, <b>HH closed</b>, <b>HH open n</b> "
                              "(n = ouverture, 1 = la moins ouverte), <b>HH pedal (chick)</b>, <b>HH ching</b> ; <b>Velocity split of …</b> : joué "
                              "à la place de l'articulation choisie au-dessus d'une vélocité (rimshot)",
                              '<b>Normal</b>; <b>Choke</b> (stops the cymbal); hi-hat: <b>HH tight</b>, <b>HH closed</b>, <b>HH open n</b> '
                              '(n = opening, 1 = least open), <b>HH pedal (chick)</b>, <b>HH ching</b>; <b>Velocity split of …</b>: played instead '
                              'of the chosen articulation above a velocity (rimshot)')],
        [T('Note', 'Note'), T("note MIDI par défaut dans le plug-in (General MIDI deviné d'après les noms ; les autres articulations "
                              "prennent des notes libres à partir de 21)", 'default MIDI note in the plug-in (General MIDI guessed from the names; '
                              'the other articulations get free notes from 21)')],
        [T('Coups', 'Hits'), T('nombre de marqueurs « hit » dans la région (rouge : aucun)', 'number of "hit" markers in the region (red: none)')]],
        [30, 150]), Spacer(1, 3 * mm),
          P(T("<b>ADD REGION (TIME SEL.)</b> crée une région sur la sélection de temps ; <b>RELOAD REGIONS</b> relit les régions "
              "après un changement dans REAPER.",
              "<b>ADD REGION (TIME SEL.)</b> creates a region on the time selection; <b>RELOAD REGIONS</b> reads the regions again "
              "after a change in REAPER.")),
          PageBreak(),
          P(T('Onglet 3 - HITS', 'Tab 3 - HITS'), 'h2'),
          shot('kb_hits', T('Détection des coups : un marqueur « hit » par coup.', 'Hit detection: one "hit" marker per hit.'), 165)]
    s += B([T("<b>DETECT ALL REGIONS</b> place un marqueur nommé <b>hit</b> sur l'attaque de chaque coup, d'après le micro de "
              "proximité de la pièce (ou la somme des ambiances s'il n'y en a pas). Les anciens marqueurs de la région sont remplacés.",
              '<b>DETECT ALL REGIONS</b> places a marker named <b>hit</b> on the attack of every hit, from the close mic of the piece '
              '(or the sum of the ambience mics if there is none). The old markers of the region are replaced.'),
            T("<b>Vérifiez</b> : déplacez, supprimez ou ajoutez des marqueurs <b>hit</b> à la main dans REAPER, c'est eux qui comptent.",
              '<b>Check them</b>: move, delete or add <b>hit</b> markers by hand in REAPER, they are what counts.'),
            T('<b>SENSITIVITY</b> : jusqu\'à combien de dB sous le coup le plus fort un coup est encore détecté (40 dB par défaut) ;',
              '<b>SENSITIVITY</b>: how many dB below the loudest hit a hit is still detected (40 dB by default);'),
            T('<b>MIN GAP</b> : temps minimum entre deux coups (60 ms) ; <b>MAX TAIL</b> : longueur maximale gardée par coup (6 s).',
              '<b>MIN GAP</b>: shortest time between two hits (60 ms); <b>MAX TAIL</b>: longest sample kept per hit (6 s).')])
    s += [PageBreak(),
          P(T('Onglet 4 - BUILD', 'Tab 4 - BUILD'), 'h2'),
          shot('kb_build', T("Analyse : couches, mémoire, avertissements, puis construction du kit.",
                             'Analysis: layers, memory, warnings, then the kit is built.'), 165)]
    s += B([T("<b>KIT NAME</b> : nom du kit (et de son dossier) ; <b>MAX LAYERS</b> : au-delà, les couches gardées sont réparties "
              "du plus doux au plus fort ;", '<b>KIT NAME</b>: name of the kit (and of its folder); <b>MAX LAYERS</b>: above it, the '
              'layers kept are spread from the softest to the loudest;'),
            T("<b>groupes d'ambiance</b> : allumé = étouffé avec le micro de proximité quand le fût est refrappé (comme des overheads) ; "
              "éteint = la queue continue (rooms) ;", '<b>ambience groups</b>: lit = damped with the close mic when the shell is hit '
              'again (like overheads); off = the tail rings on (rooms);'),
            T("<b>ANALYSE</b> lit chaque coup : nombre de couches, vélocité (VEL) ou round robins (RR), queues coupées par le coup "
              "suivant, coups écrêtés, mémoire nécessaire ;", '<b>ANALYSE</b> reads every hit: number of layers, velocity (VEL) or round '
              'robins (RR), tails cut by the next hit, clipped hits, memory needed;'),
            T("<b>BUILD KIT</b> écrit le kit (en <b>24 bits</b> s'il tient dans la mémoire du plug-in, sinon en 16 bits) et met à jour "
              "la liste des kits. REAPER reste utilisable pendant le travail.",
              '<b>BUILD KIT</b> writes the kit (in <b>24 bits</b> when it fits in the plug-in memory, otherwise in 16 bits) and updates '
              'the kit list. REAPER stays usable while it works.'),
            T("une articulation sautée dit pourquoi : <b>no hit</b> (aucun marqueur <b>hit</b> dans sa région), "
              "<b>no mic</b> (aucune piste de proximité ni groupe d'ambiance : voir l'onglet 1), <b>silent</b> (les pistes "
              "sont muettes à l'endroit des coups ; la piste lue et le niveau du premier coup s'affichent dessous).",
              'a skipped articulation tells why: <b>no hit</b> (no <b>hit</b> marker in its region), <b>no mic</b> (no close '
              'track and no ambience group: see tab 1), <b>silent</b> (the tracks are silent where the hits are; the track '
              'read and the level of the first hit are shown under it).')])
    s += [P(T("Ce que fait le script pour chaque coup : il commence 1 ms avant l'attaque (tous les micros alignés, en phase), "
              "coupe chaque micro à la fin réelle de sa queue (60 dB sous sa crête, avec un fondu de 10 ms), ignore les bruits "
              "qui reviennent après 500 ms de silence, mesure la force du coup sur le micro de proximité et estime le "
              "panoramique de la pièce d'après les overheads.",
              "What the script does for each hit: it starts 1 ms before the attack (all mics aligned, in phase), trims each mic "
              "at the real end of its tail (60 dB under its peak, with a 10 ms fade), ignores noises coming back after 500 ms of "
              "silence, measures the strength of the hit on the close mic and estimates the pan of the piece from the overheads.")),
          PageBreak()]
    # ---------------------------------------------------------------- plug-in
    s += [P(T('3. Le plug-in RMcustomdrums', '3. The RMcustomdrums plug-in'), 'h1'),
          P(T("Insérez <b>RMcustomdrums</b> sur une piste MIDI (catégorie Instruments). Le premier kit de la liste se charge ; "
              "l'en-tête affiche son nom, sa taille et sa résolution. Un nouveau kit arrive avec ses réglages par défaut ; à la "
              "réouverture d'un projet, le kit, la carte MIDI et tous les réglages sont rappelés.",
              "Insert <b>RMcustomdrums</b> on a MIDI track (Instruments category). The first kit of the list loads; the header "
              "shows its name, size and resolution. A new kit comes with its default settings; when a project is reopened, the "
              "kit, the MIDI map and every setting are recalled.")),
          P(T('Souris et clavier', 'Mouse and keyboard'), 'h2')]
    s += B([T('glisser verticalement : changer une valeur ; <b>Shift</b> : réglage fin ; molette : pas à pas ; <b>Ctrl-clic</b> : valeur par défaut ;',
              'vertical drag: change a value; <b>Shift</b>: fine; wheel: step by step; <b>Ctrl-click</b>: default value;'),
            T('clic sur une valeur (double-clic sur un réglage de la page KIT) : saisie au clavier (ex. <i>-3,5</i>, <i>L30</i>, <i>C</i>, <i>off</i>) ;',
              'click a value (double-click a KIT page setting): type it (e.g. <i>-3.5</i>, <i>L30</i>, <i>C</i>, <i>off</i>);'),
            T('double-clic sur le nom <b>RMcustomdrums</b> : vert / orange ; tirer le coin de la fenêtre : redimensionner.',
              'double-click the <b>RMcustomdrums</b> name: green / orange; drag the window corner: resize.')])
    s += [P('MIXER', 'h2'),
          P(T("Une tranche par pièce, puis une par groupe d'ambiance, et le Master. Au-delà de 16 tranches, les boutons &lt; &gt; "
              "font défiler. Chaque tranche : pan (puissance constante en mono, balance en stéréo), <b>M</b>, <b>S</b>, <b>Ø</b>, "
              "routage <b>MAIN / DIRECT / MAIN+DIR</b> et fader de -60 à +12 dB. Sous le routage, <b>OUT n</b> indique la sortie "
              "directe de la tranche (sorties 1-2 = Main) ; une pièce enregistrée sans micro de proximité affiche "
              "<b>NO CLOSE MIC</b> : on l'entend dans les tranches d'ambiance.",
              "One strip per piece, then one per ambience group, and the Master. Beyond 16 strips, the &lt; &gt; buttons scroll. "
              "Each strip: pan (constant power in mono, balance in stereo), <b>M</b>, <b>S</b>, <b>Ø</b>, <b>MAIN / DIRECT / "
              "MAIN+DIR</b> routing and a fader from -60 to +12 dB. Under the routing, <b>OUT n</b> shows the strip's direct "
              "output (outputs 1-2 = Main); a piece recorded without a close mic shows <b>NO CLOSE MIC</b>: you hear it in the "
              "ambience strips.")),
          P(T("Pour utiliser les sorties directes, augmentez le nombre de canaux de la piste et envoyez chaque sortie vers une "
              "piste de destination.", 'To use the direct outputs, raise the number of track channels and send each output to a '
              'destination track.')),
          PageBreak(),
          P('KIT', 'h2'),
          shot('cd_kit', T('Page KIT : choix du kit et réglages par pièce.', 'KIT page: kit choice and per-piece settings.')),
          P(T("Un clic sur le nom d'une pièce la fait jouer (pré-écoute), avec les réglages actuels du mixeur.", 'Click a piece name to hear it (preview), with the current mixer settings.')),
          P(T("<b>&lt; &gt;</b> choisissent le kit, <b>RESCAN</b> relit la liste après une construction. Pour chaque pièce :",
              '<b>&lt; &gt;</b> pick the kit, <b>RESCAN</b> reads the list again after a build. For each piece:')),
          table([T('Réglage', 'Setting'), T('Rôle', 'Function')], [
              [T("Envois d'ambiance", 'Ambience sends'), T("quantité de la pièce dans chaque groupe d'ambiance (0 dB = tel qu'enregistré, -inf = rien) ; grisé : ce micro ne l'a pas captée",
                                                         'how much of the piece reaches each ambience group (0 dB = as recorded, -inf = none); greyed: that mic did not capture it')],
              ['MIC 2', T('niveau du second micro mono de la pièce (caisse claire dessous, kick out…)', 'level of the second mono mic of the piece (snare bottom, kick out…)')],
              ['TUNE', T('accord ±2 demi-tons (tous les micros)', 'tuning ±2 semitones (all mics)')],
              ['DAMP', T('raccourcit la résonance (0 % = naturel)', 'shortens the ring (0 % = natural)')],
              ['START', T('saute les premières ms du coup', 'skips the first ms of the hit')],
              ['PROB', T("probabilité qu'un coup soit joué", 'chance that a hit is played')],
              ['VEL MIN / MAX', T('fenêtre de vélocité acceptée', 'velocity window accepted')]], [35, 145]),
          PageBreak(),
          P('MAPPING', 'h2'),
          shot('cd_mapping', T('Page MAPPING.', 'MAPPING page.'))]
    s += B([T('<b>LEARN</b> : cliquez puis frappez le pad ; <b>LEARN ALL</b> : toutes les articulations dans l\'ordre ;',
              '<b>LEARN</b>: click, then hit the pad; <b>LEARN ALL</b>: every articulation in turn;'),
            T("<b>NOTE 1 / NOTE 2</b> : deux notes par articulation (deux pads, ou un pad et une touche du clavier). LEARN met la nouvelle note en NOTE 1 et fait passer l'ancienne en NOTE 2 ; une note ne joue qu'une articulation ;",
              '<b>NOTE 1 / NOTE 2</b>: two notes per articulation (two pads, or a pad and a keyboard key). LEARN puts the new note in NOTE 1 and moves the previous one to NOTE 2; a note plays only one articulation;'),
            T('clic sur une case de note : saisie au clavier du numéro (ex. <i>36</i>), « - » pour la vider ; Échap arrête le LEARN ;',
              'click a note box: type the number (e.g. <i>36</i>), "-" to clear it; Esc stops LEARN;'),
            T("clic sur le nom d'une articulation : elle est jouée (pré-écoute) ;", 'click an articulation name: it is played (preview);'),
            T('<b>KIT DEFAULT</b> : notes choisies dans RM custom kit Buddy ; <b>CLEAR</b> : tout effacer ;',
              '<b>KIT DEFAULT</b>: notes chosen in RM custom kit Buddy; <b>CLEAR</b>: clear everything;'),
            T('<b>VEL</b> : variante jouée au-dessus de la vélocité réglée en page ENGINE (116 par défaut) ;',
              '<b>VEL</b>: variation played above the velocity set on the ENGINE page (116 by default);'),
            T("glissez un fichier .txt de noms de notes (<i>38 Snare Center</i>) pour importer une carte ; l'action "
              "<b>RMcustomdrums - Save map</b> enregistre la carte en cours (fenêtre ouverte) dans <b>LOAD 1-8</b>.",
              'drop a note-name .txt file (<i>38 Snare Center</i>) to import a map; the <b>RMcustomdrums - Save map</b> action '
              'saves the current map (window open) into <b>LOAD 1-8</b>.')])
    s += [P('ENGINE', 'h2'),
          P(T("Mêmes réglages que RM90sRockDrums : charleston au CC4 (<b>FOLLOW</b>, <b>INVERT</b>, <b>PEDAL</b>, <b>CALIB</b> ; les zones "
              "d'ouverture suivent le nombre d'opens du kit), courbe de vélocité, seuil de la variante de vélocité, fatigue, "
              "étouffement au retrigger, aléas (volume, hauteur, couleur, attaque) et sortie MIDI (THRU, EAT ALL, EAT PLAYED, "
              "EAT SELECTED).",
              "Same settings as RM90sRockDrums: hi-hat on CC4 (<b>FOLLOW</b>, <b>INVERT</b>, <b>PEDAL</b>, <b>CALIB</b>; the opening "
              "zones follow the number of opens in the kit), velocity curve, velocity split threshold, fatigue, retrigger damp, "
              "randomness (volume, pitch, tone, attack) and MIDI output (THRU, EAT ALL, EAT PLAYED, EAT SELECTED).")),
          shot('cd_engine', T('Page ENGINE.', 'ENGINE page.')),
          PageBreak()]
    # ---------------------------------------------------------------- moteur
    s += [P(T('Comment le moteur joue votre kit', 'How the engine plays your kit'), 'h1')]
    s += B([T("<b>Couches de vélocité</b> : le moteur prend les couches proches de la force visée, en tire une au hasard, jamais l'une "
              "des deux dernières, puis corrige le niveau exact.",
              '<b>Velocity layers</b>: the engine takes the layers close to the target strength, picks one at random, never one of '
              'the last two, then corrects the exact level.'),
            T("<b>Round robins</b> : si les coups d'une articulation ont presque tous la même force, ils tournent simplement.",
              '<b>Round robins</b>: when the hits of an articulation all have about the same strength, they simply rotate.'),
            T("<b>Fûts</b> : un nouveau coup étouffe le micro de proximité et les groupes « étouffés » (OH) du coup précédent selon sa "
              "force ; les autres ambiances continuent.",
              '<b>Shells</b>: a new hit damps the close mic and the "damped" groups (OH) of the previous hit by its strength; the other '
              'ambiences ring on.'),
            T('<b>Cymbales</b> : les voix précédentes baissent d\'environ 4 dB ; un choke (ou l\'aftertouch polyphonique) les arrête en 80 ms.',
              '<b>Cymbals</b>: earlier voices drop by about 4 dB; a choke (or polyphonic aftertouch) stops them within 80 ms.'),
            T("<b>Charleston</b> : une articulation qui ferme coupe les opens ; avec FOLLOW, la note suit la pédale : très fermé = tight, "
              "puis closed, puis les opens de la moins ouverte à la plus ouverte.",
              '<b>Hi-hat</b>: a closing articulation cuts the opens; with FOLLOW, the note follows the pedal: fully closed = tight, then '
              'closed, then the opens from least to most open.')])
    s += [P(T('Mémoire', 'Memory'), 'h2'),
          P(T("Un JSFX dispose d'environ 128 millions de cases mémoire. Le kit y est compacté : 2 échantillons par case en 24 bits "
              "(environ 255 millions d'échantillons), 3 par case en 16 bits (environ 380 millions). La jauge de l'onglet BUILD "
              "montre la place prise ; si le kit est trop gros, baissez MAX LAYERS ou MAX TAIL.",
              "A JSFX has about 128 million memory slots. The kit is packed into them: 2 samples per slot in 24 bits (about 255 "
              "million samples), 3 per slot in 16 bits (about 380 million). The BUILD tab gauge shows the room taken; if the kit "
              "is too large, lower MAX LAYERS or MAX TAIL.")),
          Spacer(1, 4 * mm),
          box(T('À NE PAS OUBLIER', "DON'T FORGET"),
              T("Une région par articulation, nommée <b>Pièce - Articulation</b>. Laissez sonner chaque coup. Vérifiez les marqueurs "
                "<b>hit</b> après la détection. Après chaque construction, cliquez <b>RESCAN</b> dans la page KIT du plug-in. "
                "Pour enregistrer une carte, la fenêtre de RMcustomdrums doit être ouverte.",
                "One region per articulation, named <b>Piece - Articulation</b>. Let every hit ring out. Check the <b>hit</b> markers "
                "after detection. After each build, click <b>RESCAN</b> on the plug-in's KIT page. To save a map, the RMcustomdrums "
                "window must be open.")),
          Spacer(1, 8 * mm), P('ReNo Mellow', 'sub')]
    doc.build(s)
    print(out)

for l in ('fr', 'en'): build(l)
