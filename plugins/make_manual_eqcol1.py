# Manuels RMdeResLive, RMtonalGE9, RM1982Bass, RM1982Inflat, RM1982Pre, RM1982REC, RM1982Sat (FR / EN)
# python3 make_manual_eqcol1.py (dans plugins/) ; mise en page et textes communs de make_manual_dyn.py
from make_manual_dyn import install_fr, install_en, KB, TM, build
from make_manual_dyn2 import presets_fr, presets_en
from make_manual_dyn3 import NOPRE_FR, NOPRE_EN

def inst(lang, n, cat, extra):
    t = (install_fr if lang == 'FR' else install_en)(n)
    t = [x.replace('<b>Dynamics</b>', '<b>%s</b>' % cat) for x in t]
    return t + [extra]

# Textes communs : étages de gain avec vumètres (RM1982Pre, RM1982Sum, RMdrumsat)
def meters_fr(n):
    return [
     "BUL:<b>DRIVE</b> règle le niveau envoyé dans le circuit et il est compensé en sortie : <b>la couleur change, pas le volume</b>. "
     "<b>GAIN</b> est un volume propre, appliqué après la couleur.",
     "BUL:<b>CALIB</b> (−28 à −6 dBFS RMS) fixe le niveau qui donne 0 VU (défaut −18 dBFS = +4 dBu). Plus le signal dépasse ce 0 VU, plus la "
     "couleur apparaît : sur des pistes enregistrées très fort, descendez CALIB vers −14 dBFS pour garder le même comportement.",
     "BUL:<b>VU</b> : vraie valeur RMS avec la balistique normalisée (99 % de la déviation en 300 ms). <b>PEAK</b> : crête échantillon, "
     "maintien 1,5 s ; la valeur maximale s'affiche dessous, un clic dessus la remet à zéro.",
     "BUL:<b>METER IN / OUT</b> : mesure avant ou après le gain. <b>AES17 +3</b> ajoute 3 dB au RMS (un sinus lit alors la même valeur en RMS et "
     "en crête).",
     "BUL:<b>HQ</b> : suréchantillonnage ×2 de la saturation (moins de repliement) avec 46 échantillons de latence, compensés par REAPER. "
     "Éteint par défaut (latence nulle).",
     "BUL:En sortie, un écrêteur interne coupe à 0 dBFS ; le voyant <b>CLIP</b> s'allume quand il agit.",
    ]
def meters_en(n):
    return [
     "BUL:<b>DRIVE</b> sets the level sent into the circuit and is compensated at the output: <b>the colour changes, not the volume</b>. "
     "<b>GAIN</b> is a clean volume, applied after the colour.",
     "BUL:<b>CALIB</b> (−28 to −6 dBFS RMS) sets the level that reads 0 VU (default −18 dBFS = +4 dBu). The further the signal goes past that "
     "0 VU, the more colour appears: on tracks recorded very hot, move CALIB towards −14 dBFS to keep the same behaviour.",
     "BUL:<b>VU</b>: true RMS value with standard ballistics (99 % of the swing in 300 ms). <b>PEAK</b>: sample peak, 1.5 s hold; the "
     "maximum is shown below, click it to reset.",
     "BUL:<b>METER IN / OUT</b>: metering before or after the gain. <b>AES17 +3</b> adds 3 dB to the RMS (a sine then reads the same in RMS "
     "and peak).",
     "BUL:<b>HQ</b>: ×2 oversampling of the saturation (less aliasing) with 46 samples of latency, compensated by REAPER. Off by default "
     "(zero latency).",
     "BUL:At the output, an internal clipper cuts at 0 dBFS; the <b>CLIP</b> light shows when it acts.",
    ]

# ================================================================ RMdeResLive
PDL = "12 presets d'usine (Drum Room, Vox, Kick, Snare, Cymbals Help, Bass Cleaner…), tous prévus pour être utilisés avec LEARN"
PDL_EN = "12 factory presets (Drum Room, Vox, Kick, Snare, Cymbals Help, Bass Cleaner…), all meant to be used with LEARN"
DL = dict(name='RMdeResLive', img='rmdereslive_face.png', version='1.0')
DL['FR'] = dict(
 sub="Égaliseur de résonances appris, latence nulle (pour le live)",
 cap="La façade de RMdeResLive (rendu par le code du plug-in, couleur verte, réglages par défaut, avant LEARN).",
 S=[
  ('1. Présentation', [
   "<b>RMdeResLive</b> est la version « scène » de RMdeRes. Au lieu d'analyser le son en continu (ce qui demande de la latence), il "
   "<b>apprend</b> les résonances pendant 12 secondes, puis les transforme en un <b>égaliseur fixe à latence nulle</b>. Idéal pour un micro "
   "de voix qui siffle, une grosse caisse qui résonne, une pièce qui bourdonne : on apprend pendant la balance, et l'EQ reste en place pour "
   "le concert.",
   "IMAGE",
   "<b>LEARN</b> : 12 s d'analyse fine (environ 6 Hz par bande). Chaque pic qui dépasse son octave d'au moins 3 dB devient un <b>nœud</b> "
   "(24 au maximum), avec sa fréquence, sa largeur et son importance. Les nœuds sont enregistrés avec le projet. Ensuite, plus rien ne bouge : "
   "des cloches d'EQ en série, aucune modulation, aucune latence. Pas d'écrêteur interne.",
  ]),
  ('2. Installation', inst('FR', 'RMdeResLive', 'EQ', presets_fr(PDL))),
  ('3. Utilisation', [
   "<b>1.</b> Choisissez un preset proche. <b>2.</b> Faites jouer la source (ou la musique) et cliquez <b>LEARN</b> : la barre de progression "
   "avance pendant 12 s. <b>3.</b> Les nœuds apparaissent dans l'écran ; réglez la profondeur des coupes avec <b>DEPTH</b>. <b>4.</b> Allumez "
   "<b>DELTA</b> pour écouter ce qui est retiré, puis éteignez-le.",
   "BUL:<b>NODES</b> retire les nœuds du moins marqué au plus marqué (0 = tous gardés, 23 = seul le plus résonant reste).",
   "BUL:Dans l'écran : clic sur un nœud = l'allumer ou l'éteindre ; glisser = le déplacer. <b>CLEAR</b> efface l'apprentissage.",
   "BUL:<b>LEARN FROM 3/4</b> apprend sur les entrées 3/4 (par exemple le micro seul, pendant que la piste reçoit le mix).",
  ]),
  ('4. Réglages', ['TABLE']),
  ('5. Souris et clavier', None),
  ('6. Questions fréquentes', [
   "QA:Quelle différence avec RMdeRes ?|RMdeRes suit le son en continu (environ 43 ms de latence) et ne coupe que lorsque la résonance est là. "
   "RMdeResLive coupe en permanence ce qu'il a appris, sans latence : parfait pour la scène ou l'enregistrement.",
   "QA:Faut-il refaire LEARN ?|Oui si la source, le micro ou la pièce changent. Sinon, les nœuds restent enregistrés dans le projet.",
   "QA:AUTO GAIN ?|Compensation fixe de l'énergie retirée, calculée sur le spectre appris, pour comparer à niveau égal.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('DEPTH', '0 à 20 (déf. 12)', 'Profondeur des coupes (excès appris × DEPTH).'),
  ('DETAIL', '0 à 20 (déf. 12,3)', 'Largeur des cloches : de ×1,5 (larges) à ×0,5 (étroites) du Q appris.'),
  ('MODE SOFT / HARD', 'boutons', 'SOFT adoucit les petites coupes ; HARD les applique telles quelles.'),
  ('APPLY TO', 'L+R / MID / SIDE', 'Canaux traités.'),
  ('LEARN FROM', 'IN / EXT 3/4', 'Source de l\'apprentissage.'),
  ('FOCUS 1 et 2 (FREQ, GAIN, Q)', '20 Hz–20 kHz / ±12 dB / 0,1–10', 'Deux cloches de pondération : +6 dB = coupes ×2, −6 dB = coupes ÷2 (déf. 500 Hz et 4,8 kHz, +6 dB).'),
  ('LO / HI', '20 Hz – 20 kHz', 'Bande de travail (déf. 33 Hz – 20 kHz), pentes 6 à 96 dB/oct.'),
  ('NODES', '0 à 23', 'Nombre de nœuds retirés, du plus faible au plus fort.'),
  ('OUTPUT', '−12 à +12 dB', 'Gain de sortie.'),
  ('LEARN / CLEAR / AUTO GAIN / DELTA', 'boutons', 'Apprentissage, effacement, compensation, écoute de ce qui est retiré.'),
 ],
)
DL['EN'] = dict(
 sub="Learned resonance EQ, zero latency (for live use)",
 cap="The RMdeResLive panel (rendered from the plug-in code, green colour, default settings, before LEARN).",
 S=[
  ('1. Overview', [
   "<b>RMdeResLive</b> is the \"stage\" version of RMdeRes. Instead of analysing the sound continuously (which needs latency), it <b>learns</b> "
   "the resonances for 12 seconds, then turns them into a <b>fixed, zero-latency EQ</b>. Ideal for a whistling vocal mic, a ringing kick or a "
   "booming room: learn during soundcheck, and the EQ stays in place for the show.",
   "IMAGE",
   "<b>LEARN</b>: 12 s of fine analysis (about 6 Hz per band). Each peak sticking out of its octave by at least 3 dB becomes a <b>node</b> "
   "(24 at most), with its frequency, width and importance. Nodes are saved with the project. After that nothing moves: EQ bells in series, "
   "no modulation, no latency. No internal clipper.",
  ]),
  ('2. Installation', inst('EN', 'RMdeResLive', 'EQ', presets_en(PDL_EN))),
  ('3. How to use it', [
   "<b>1.</b> Pick a close preset. <b>2.</b> Play the source (or the music) and click <b>LEARN</b>: the progress bar runs for 12 s. <b>3.</b> "
   "Nodes appear in the display; set the depth of the cuts with <b>DEPTH</b>. <b>4.</b> Turn on <b>DELTA</b> to hear what is removed, then turn it off.",
   "BUL:<b>NODES</b> removes nodes from the weakest to the strongest (0 = all kept, 23 = only the most resonant one stays).",
   "BUL:In the display: click a node = turn it on or off; drag = move it. <b>CLEAR</b> erases the learning.",
   "BUL:<b>LEARN FROM 3/4</b> learns from inputs 3/4 (for example the mic alone, while the track receives the mix).",
  ]),
  ('4. Controls', ['TABLE']),
  ('5. Mouse and keyboard', None),
  ('6. FAQ', [
   "QA:What is the difference with RMdeRes?|RMdeRes follows the sound continuously (about 43 ms of latency) and only cuts when the resonance is "
   "there. RMdeResLive permanently cuts what it learned, with no latency: perfect for stage or recording.",
   "QA:Do I need to LEARN again?|Yes if the source, the mic or the room changes. Otherwise the nodes stay saved in the project.",
   "QA:AUTO GAIN?|Fixed make-up for the removed energy, computed from the learned spectrum, to compare at equal level.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('DEPTH', '0 to 20 (def. 12)', 'Depth of the cuts (learned excess × DEPTH).'),
  ('DETAIL', '0 to 20 (def. 12.3)', 'Bell width: from ×1.5 (wide) to ×0.5 (narrow) of the learned Q.'),
  ('MODE SOFT / HARD', 'buttons', 'SOFT softens small cuts; HARD applies them as they are.'),
  ('APPLY TO', 'L+R / MID / SIDE', 'Processed channels.'),
  ('LEARN FROM', 'IN / EXT 3/4', 'Learning source.'),
  ('FOCUS 1 and 2 (FREQ, GAIN, Q)', '20 Hz–20 kHz / ±12 dB / 0.1–10', 'Two weighting bells: +6 dB = cuts ×2, −6 dB = cuts ÷2 (def. 500 Hz and 4.8 kHz, +6 dB).'),
  ('LO / HI', '20 Hz – 20 kHz', 'Working band (def. 33 Hz – 20 kHz), slopes 6 to 96 dB/oct.'),
  ('NODES', '0 to 23', 'Number of nodes removed, weakest first.'),
  ('OUTPUT', '−12 to +12 dB', 'Output gain.'),
  ('LEARN / CLEAR / AUTO GAIN / DELTA', 'buttons', 'Learning, clearing, make-up, listening to what is removed.'),
 ],
)

# ================================================================ RMtonalGE9
GE = dict(name='RMtonalGE9', img='rmtonalge9_face.png', version='1.1')
GE['FR'] = dict(
 sub="Égaliseur graphique 9 bandes accordé sur une note, format pédale",
 cap="La façade de RMtonalGE9 (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RMtonalGE9</b> est un égaliseur graphique au format pédale dont les bandes <b>suivent une note</b> : réglé sur E, les bandes tombent sur "
   "les E de la gamme tempérée, donc en accord avec la tonalité du morceau ou l'accordage de l'instrument. Pratique pour une guitare, une basse "
   "ou un clavier : on renforce ou on creuse la note elle-même et ses octaves.",
   "IMAGE",
   "Les bandes 1 à 8 (THUMP, BODY, MUD, BOX, HONK, BITE, EDGE, FIZZ) sont sur les octaves de la note choisie, la bande 1 entre 55 et 104 Hz. "
   "En E (défaut) : environ 82, 165, 330, 659 Hz, 1,3, 2,6, 5,3 et 10,5 kHz. La bande 9, <b>AIR</b>, est un plateau d'aigus. L'écran "
   "<b>RESPONSE</b> montre la courbe obtenue.",
   "<b>Circuit</b> : modèle analogique de pédale à gyrateurs : la largeur des bandes s'élargit aux petits réglages, et l'ampli op a sa marge "
   "(9 V, saturation douce signalée par la LED <b>SAT</b>). Les faders voisins ne s'additionnent pas : la courbe suit les faders (tous à +12 "
   "donnent environ +12 dB). Avec tous les réglages à 0, le son reste celui de l'entrée. Latence nulle.",
  ]),
  ('2. Installation', inst('FR', 'RMtonalGE9', 'EQ', NOPRE_FR)),
  ('3. Réglages', ['TABLE']),
  ('4. Souris et clavier', None),
  ('5. Bien démarrer', [
   "<b>1.</b> Réglez <b>TUNING</b> sur la tonalité du morceau ou la note la plus jouée (E pour une guitare en accordage standard). "
   "<b>2.</b> Montez ou baissez les faders : un réglage de ±3 à ±6 dB suffit souvent. <b>3.</b> Rattrapez le volume avec <b>LEVEL</b>.",
   "BUL:<b>Guitare saturée</b> : baissez MUD (bas-médium), montez un peu BITE.",
   "BUL:<b>Basse</b> : TUNING sur la note fondamentale du morceau, THUMP et BODY pour le poids, BOX pour retirer le carton.",
   "BUL:<b>Instrument accordé plus bas ou plus haut</b> : <b>REF</b> déplace toutes les bandes (A4 de 432 à 446 Hz).",
  ]),
  ('6. Questions fréquentes', [
   "QA:Que fait IN CAL ?|Il indique le niveau en dBu de votre interface pour 0 dBFS : le plug-in sait ainsi à quelle tension correspond le "
   "signal et la saturation de l'ampli op arrive au même niveau que sur une vraie pédale. 0 convient dans la plupart des cas.",
   "QA:La LED SAT est rouge ?|La sortie dépasse 0 dBFS. Le plug-in n'écrête pas lui-même : baissez <b>LEVEL</b>.",
   "QA:Un projet fait avec la 1.0 sonne moins fort ?|C'est normal si plusieurs faders voisins sont montés : en 1.0 ils s'additionnaient. "
   "Montez <b>LEVEL</b> ou les faders.",
   "QA:ON / BYPASS ?|Clic sur la pédale : bypass transparent, comme un vrai commutateur.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('THUMP à FIZZ', '−12 à +12 dB', 'Bandes 1 à 8, sur les octaves de la note TUNING.'),
  ('AIR', '−12 à +12 dB', 'Plateau d\'aigus (mi-gain à 0,75 × la fréquence de sa note, au plus 16 kHz).'),
  ('LEVEL', '−12 à +12 dB', 'Volume de sortie.'),
  ('TUNING', 'C à B (déf. E)', 'Note sur laquelle les bandes sont accordées.'),
  ('REF', '432 à 446 Hz (déf. 440)', 'Fréquence du la (A4) de référence.'),
  ('IN CAL', '−12 à +24 dBu (déf. 0)', 'Niveau de l\'interface pour 0 dBFS.'),
  ('ON / BYPASS', 'clic sur la pédale', 'Bypass.'),
 ],
)
GE['EN'] = dict(
 sub="9-band graphic EQ tuned to a note, pedal format",
 cap="The RMtonalGE9 panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RMtonalGE9</b> is a pedal-format graphic EQ whose bands <b>follow a note</b>: set to E, the bands land on the Es of the equal-tempered "
   "scale, so they are in tune with the song's key or the instrument's tuning. Handy for guitar, bass or keys: you boost or cut the note "
   "itself and its octaves.",
   "IMAGE",
   "Bands 1 to 8 (THUMP, BODY, MUD, BOX, HONK, BITE, EDGE, FIZZ) sit on the octaves of the chosen note, band 1 between 55 and 104 Hz. In E "
   "(default): about 82, 165, 330, 659 Hz, 1.3, 2.6, 5.3 and 10.5 kHz. Band 9, <b>AIR</b>, is a high shelf. The <b>RESPONSE</b> display "
   "shows the resulting curve.",
   "<b>Circuit</b>: analogue gyrator pedal model: bands widen at small settings, and the op-amp has its headroom (9 V, soft "
   "saturation shown by the <b>SAT</b> LED). Neighbouring faders do not add up: the curve follows the faders (all at +12 give about +12 dB). "
   "With every control at 0, the sound stays that of the input. Zero latency.",
  ]),
  ('2. Installation', inst('EN', 'RMtonalGE9', 'EQ', NOPRE_EN)),
  ('3. Controls', ['TABLE']),
  ('4. Mouse and keyboard', None),
  ('5. Getting started', [
   "<b>1.</b> Set <b>TUNING</b> to the song's key or the most played note (E for a guitar in standard tuning). <b>2.</b> Raise or lower the "
   "faders: ±3 to ±6 dB is often enough. <b>3.</b> Match the volume with <b>LEVEL</b>.",
   "BUL:<b>Distorted guitar</b>: lower MUD (low-mid), raise BITE a little.",
   "BUL:<b>Bass</b>: TUNING on the song's root note, THUMP and BODY for weight, BOX to remove boxiness.",
   "BUL:<b>Instrument tuned lower or higher</b>: <b>REF</b> moves every band (A4 from 432 to 446 Hz).",
  ]),
  ('6. FAQ', [
   "QA:What does IN CAL do?|It tells the plug-in your interface's dBu level at 0 dBFS, so it knows what voltage the signal stands for and the "
   "op-amp saturates at the same level as a real pedal. 0 suits most cases.",
   "QA:The SAT LED is red?|The output goes above 0 dBFS. The plug-in does not clip by itself: lower <b>LEVEL</b>.",
   "QA:A project made with 1.0 sounds quieter?|This is normal when several neighbouring faders are raised: in 1.0 they added up. Raise "
   "<b>LEVEL</b> or the faders.",
   "QA:ON / BYPASS?|Click the pedal: transparent bypass, like a real footswitch.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('THUMP to FIZZ', '−12 to +12 dB', 'Bands 1 to 8, on the octaves of the TUNING note.'),
  ('AIR', '−12 to +12 dB', 'High shelf (half gain at 0.75 × its note frequency, at most 16 kHz).'),
  ('LEVEL', '−12 to +12 dB', 'Output volume.'),
  ('TUNING', 'C to B (def. E)', 'Note the bands are tuned to.'),
  ('REF', '432 to 446 Hz (def. 440)', 'Reference A4 frequency.'),
  ('IN CAL', '−12 to +24 dBu (def. 0)', 'Interface level at 0 dBFS.'),
  ('ON / BYPASS', 'click the pedal', 'Bypass.'),
 ],
)

# ================================================================ RM1982Bass
PBA = ("<b>808 Growl</b>, <b>Kick Thump</b>, <b>Small Speaker Bass</b>, <b>Tube Warmth</b>, <b>Hard Grind</b>, <b>Synth Sub Lift</b>, "
       "<b>Deep Dub</b>, <b>Rock Bass Bite</b>, <b>Harmonics Only</b>, <b>Tight Polarity Flip</b>, <b>Mix Bus Subtle</b>")
BA = dict(name='RM1982Bass', img='rm1982bass_face.png', version='2.2')
BA['FR'] = dict(
 sub="Renfort de basses par harmoniques, en parallèle",
 cap="La façade de RM1982Bass (rendu par le code du plug-in, couleur verte, réglages par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RM1982Bass</b> fait entendre le grave sur les petites enceintes (téléphone, ordinateur portable) : il crée des <b>harmoniques</b> du "
   "sub-grave et les ajoute au son. L'oreille reconstitue la fondamentale à partir de ses harmoniques, même si l'enceinte ne peut pas la jouer.",
   "IMAGE",
   "<b>Chaîne parallèle</b> : grave mono → passe-bas résonant 24 dB/oct à <b>SUB</b> → <b>DRIVE</b> → saturation (de TUBE à HARD) → passe-haut "
   "résonant 24 dB/oct à <b>FREQ</b> (seules les harmoniques au-dessus de FREQ restent) → <b>INTENSITY</b>, <b>POLARITY</b> → ajouté au son "
   "d'origine. Les mètres montrent le sub isolé (SUB), les harmoniques (HARM) et la sortie. Latence nulle, écrêteur caché à 0 dBFS.",
  ]),
  ('2. Installation', inst('FR', 'RM1982Bass', 'Color', presets_fr(PBA))),
  ('3. Réglages', ['TABLE']),
  ('4. Souris et clavier', None),
  ('5. Bien démarrer', [
   "<b>1.</b> Partez d'un preset (Small Speaker Bass, 808 Growl…). <b>2.</b> Réglez <b>SUB</b> sur la zone du grave à renforcer (40 à 60 Hz pour "
   "une grosse caisse ou une 808). <b>3.</b> Montez <b>INTENSITY</b> en écoutant sur de petites enceintes, puis vérifiez sur de grandes.",
   "BUL:<b>Basse rock</b> : CHARACTER vers 50 à 70 %, FREQ 120 à 180 Hz pour du mordant.",
   "BUL:<b>Grave plus propre en dessous</b> : ORIGINAL BASS <b>OUT</b> retire le grave d'origine sous FREQ et ne garde que les harmoniques.",
   "BUL:<b>Le grave s'annule</b> : essayez POLARITY <b>INV</b> : les harmoniques changent de phase par rapport au son d'origine.",
  ]),
  ('6. Questions fréquentes', [
   "QA:INTENSITY au minimum ?|−24 dB = OFF : rien n'est ajouté, le son ressort intact.",
   "QA:Ça bave sur un mix complet.|Baissez DRIVE ou passez CHARACTER vers TUBE ; montez FREQ pour que les harmoniques ne chargent pas le bas-médium.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('SUB', '20 à 150 Hz (déf. 45)', 'Fréquence du passe-bas qui isole le sub-grave.'),
  ('DRIVE', '0 à 36 dB (déf. 18)', 'Niveau envoyé dans la saturation.'),
  ('CHARACTER', 'TUBE à HARD (déf. 25 %)', 'TUBE : chaud, beaucoup d\'harmonique 2 ; HARD : écrêtage dur, harmoniques impaires.'),
  ('RESONANCE', '0 à 100 % (déf. 30)', 'Résonance des deux filtres (bosse à SUB et à FREQ).'),
  ('FREQ', '32 à 256 Hz (déf. 100)', 'Seules les harmoniques au-dessus de FREQ sont gardées.'),
  ('INTENSITY', 'OFF (−24) à +24 dB (déf. −6)', 'Quantité d\'harmoniques ajoutées.'),
  ('OUTPUT', '−24 à +12 dB', 'Gain de sortie.'),
  ('ORIGINAL BASS', 'IN / OUT', 'Garde ou retire le grave d\'origine sous FREQ.'),
  ('POLARITY', 'NORM / INV', 'Inverse la polarité des harmoniques.'),
 ],
)
BA['EN'] = dict(
 sub="Parallel harmonic bass enhancer",
 cap="The RM1982Bass panel (rendered from the plug-in code, green colour, default settings, no signal).",
 S=[
  ('1. Overview', [
   "<b>RM1982Bass</b> makes the low end heard on small speakers (phone, laptop): it creates <b>harmonics</b> of the sub-bass and adds them to "
   "the sound. The ear rebuilds the fundamental from its harmonics, even when the speaker cannot play it.",
   "IMAGE",
   "<b>Parallel chain</b>: mono lows → resonant 24 dB/oct low-pass at <b>SUB</b> → <b>DRIVE</b> → saturation (from TUBE to HARD) → resonant "
   "24 dB/oct high-pass at <b>FREQ</b> (only harmonics above FREQ remain) → <b>INTENSITY</b>, <b>POLARITY</b> → added to the original sound. "
   "The meters show the isolated sub (SUB), the harmonics (HARM) and the output. Zero latency, hidden clipper at 0 dBFS.",
  ]),
  ('2. Installation', inst('EN', 'RM1982Bass', 'Color', presets_en(PBA))),
  ('3. Controls', ['TABLE']),
  ('4. Mouse and keyboard', None),
  ('5. Getting started', [
   "<b>1.</b> Start from a preset (Small Speaker Bass, 808 Growl…). <b>2.</b> Set <b>SUB</b> on the low area to reinforce (40 to 60 Hz for a "
   "kick or an 808). <b>3.</b> Raise <b>INTENSITY</b> while listening on small speakers, then check on big ones.",
   "BUL:<b>Rock bass</b>: CHARACTER around 50 to 70 %, FREQ 120 to 180 Hz for bite.",
   "BUL:<b>Cleaner low end underneath</b>: ORIGINAL BASS <b>OUT</b> removes the original lows below FREQ and keeps only the harmonics.",
   "BUL:<b>The lows cancel out</b>: try POLARITY <b>INV</b>: the harmonics change phase relative to the original sound.",
  ]),
  ('6. FAQ', [
   "QA:INTENSITY at minimum?|−24 dB = OFF: nothing is added, the sound comes out untouched.",
   "QA:It gets muddy on a full mix.|Lower DRIVE or move CHARACTER towards TUBE; raise FREQ so the harmonics do not load the low-mids.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('SUB', '20 to 150 Hz (def. 45)', 'Low-pass frequency isolating the sub-bass.'),
  ('DRIVE', '0 to 36 dB (def. 18)', 'Level sent into the saturation.'),
  ('CHARACTER', 'TUBE to HARD (def. 25 %)', 'TUBE: warm, lots of 2nd harmonic; HARD: hard clipping, odd harmonics.'),
  ('RESONANCE', '0 to 100 % (def. 30)', 'Resonance of both filters (bump at SUB and at FREQ).'),
  ('FREQ', '32 to 256 Hz (def. 100)', 'Only harmonics above FREQ are kept.'),
  ('INTENSITY', 'OFF (−24) to +24 dB (def. −6)', 'Amount of harmonics added.'),
  ('OUTPUT', '−24 to +12 dB', 'Output gain.'),
  ('ORIGINAL BASS', 'IN / OUT', 'Keeps or removes the original lows below FREQ.'),
  ('POLARITY', 'NORM / INV', 'Flips the harmonics\' polarity.'),
 ],
)

# ================================================================ RM1982Inflat
INF = dict(name='RM1982Inflat', img='rm1982inflat_face.png', version='1.4')
CRED_FR = ("L'algorithme vient de <b>RCInflator 2 (Oxford Edition)</b> de lewloiwc, basé sur RCInflator de RCJacH (ajouts de sai'ke et "
           "chmaha), discuté sur le forum Cockos ; RM1982Inflat le reprend tel quel dans l'interface de la série 1982.")
CRED_EN = ("The algorithm comes from <b>RCInflator 2 (Oxford Edition)</b> by lewloiwc, based on RCInflator by RCJacH (additions by sai'ke and "
           "chmaha), discussed on the Cockos forum; RM1982Inflat uses it as is, in the 1982-series interface.")
INF['FR'] = dict(
 sub="Inflator (densité et volume perçu) de la série 1982",
 cap="La façade de RM1982Inflat (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RM1982Inflat</b> reproduit le comportement de l'Oxford Inflator : une mise en forme douce qui rend le son plus dense et plus fort à "
   "crête égale, sans le côté écrasé d'un limiteur. On l'utilise sur un master, un bus de batterie ou une voix pour gagner en présence.",
   "IMAGE",
   "La <b>courbe de transfert</b> à gauche montre la mise en forme ; les crête-mètres d'entrée et de sortie sont en haut. "
   "<b>Chaîne</b> : INPUT → écrêtage à 0 dB (CLIP 0 dB) ou à +6 dB → mise en forme polynomiale (EFFECT, CURVE) → OUTPUT → écrêteur de "
   "sécurité 0 dBFS. Latence nulle.",
   CRED_FR,
  ]),
  ('2. Installation', inst('FR', 'RM1982Inflat', 'Color', NOPRE_FR)),
  ('3. Réglages', ['TABLE']),
  ('4. Souris et clavier', None),
  ('5. Bien démarrer', [
   "<b>1.</b> Laissez CURVE à 0 et montez <b>EFFECT</b> : 30 à 60 % donnent déjà beaucoup de densité. <b>2.</b> Comparez avec <b>EFFECT IN</b> "
   "éteint ; baissez OUTPUT pour juger à volume égal. <b>3.</b> Ajustez CURVE : vers le négatif, plus doux ; vers le positif, plus marqué.",
   "BUL:<b>Master</b> : EFFECT 20 à 40 %, BAND SPLIT allumé pour que le grave ne fasse pas « respirer » l'aigu.",
   "BUL:<b>Batterie</b> : EFFECT 50 à 100 %, INPUT +2 à +6 dB.",
  ]),
  ('6. Questions fréquentes', [
   "QA:CLIP 0 dB ?|Allumé, le signal est écrêté à 0 dB avant la mise en forme, comme l'original ; éteint, il ne l'est qu'à +6 dB, ce qui "
   "laisse passer des crêtes plus fortes (l'écrêteur de sécurité final reste actif).",
   "QA:BAND SPLIT ?|Traite séparément le grave (sous 240 Hz), le médium et l'aigu (au-dessus de 2,4 kHz), avec un découpage parfaitement reconstructible.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('INPUT', '−6 à +12 dB (déf. 0)', 'Niveau d\'entrée.'),
  ('EFFECT', '0 à 100 % (déf. 0)', 'Quantité de mise en forme.'),
  ('CURVE', '−50 à +50 (déf. 0)', 'Forme de la courbe.'),
  ('OUTPUT', '−12 à 0 dB (déf. 0)', 'Niveau de sortie.'),
  ('CLIP 0 dB', 'on / off (déf. on)', 'Écrêtage à 0 dB (sinon à +6 dB) avant la mise en forme.'),
  ('BAND SPLIT', 'on / off', 'Traitement en trois bandes.'),
  ('EFFECT IN', 'on / off (déf. on)', 'Bypass de l\'effet.'),
 ],
)
INF['EN'] = dict(
 sub="Inflator (density and perceived loudness) from the 1982 series",
 cap="The RM1982Inflat panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RM1982Inflat</b> recreates the behaviour of the Oxford Inflator: a gentle shaping that makes the sound denser and louder at the same "
   "peak level, without the squashed feel of a limiter. Use it on a master, a drum bus or a vocal to gain presence.",
   "IMAGE",
   "The <b>transfer curve</b> on the left shows the shaping; input and output peak meters are at the top. <b>Chain</b>: INPUT → clipping at "
   "0 dB (CLIP 0 dB) or at +6 dB → polynomial shaping (EFFECT, CURVE) → OUTPUT → 0 dBFS safety clipper. Zero latency.",
   CRED_EN,
  ]),
  ('2. Installation', inst('EN', 'RM1982Inflat', 'Color', NOPRE_EN)),
  ('3. Controls', ['TABLE']),
  ('4. Mouse and keyboard', None),
  ('5. Getting started', [
   "<b>1.</b> Leave CURVE at 0 and raise <b>EFFECT</b>: 30 to 60 % already gives a lot of density. <b>2.</b> Compare with <b>EFFECT IN</b> off; "
   "lower OUTPUT to judge at equal volume. <b>3.</b> Adjust CURVE: negative is softer, positive more pronounced.",
   "BUL:<b>Master</b>: EFFECT 20 to 40 %, BAND SPLIT on so the lows do not make the highs \"breathe\".",
   "BUL:<b>Drums</b>: EFFECT 50 to 100 %, INPUT +2 to +6 dB.",
  ]),
  ('6. FAQ', [
   "QA:CLIP 0 dB?|On, the signal is clipped at 0 dB before shaping, like the original; off, only at +6 dB, which lets louder peaks through (the "
   "final safety clipper stays active).",
   "QA:BAND SPLIT?|Processes the lows (below 240 Hz), mids and highs (above 2.4 kHz) separately, with a perfectly reconstructable split.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('INPUT', '−6 to +12 dB (def. 0)', 'Input level.'),
  ('EFFECT', '0 to 100 % (def. 0)', 'Amount of shaping.'),
  ('CURVE', '−50 to +50 (def. 0)', 'Curve shape.'),
  ('OUTPUT', '−12 to 0 dB (def. 0)', 'Output level.'),
  ('CLIP 0 dB', 'on / off (def. on)', 'Clipping at 0 dB (otherwise +6 dB) before shaping.'),
  ('BAND SPLIT', 'on / off', 'Three-band processing.'),
  ('EFFECT IN', 'on / off (def. on)', 'Effect bypass.'),
 ],
)

# ================================================================ RM1982Pre
PPR = ("<b>SSL My Snare</b>, <b>Neve My Voice</b>, <b>API Drums</b>, <b>UniBass</b>, <b>X32 Align</b>, <b>Acoustic G Classic Shine</b>, "
       "<b>Gtr Bite</b>, <b>Tube Depth</b>")
PRE = dict(name='RM1982Pre', img='rm1982pre_face.png', version='1.8')
PRE['FR'] = dict(
 sub="Étage de gain de préampli coloré, avec vumètres",
 cap="La façade de RM1982Pre (rendu par le code du plug-in, couleur verte, réglages par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RM1982Pre</b> ajoute la couleur d'un <b>préampli de console</b> à une piste, avec un vrai étage de gain et des vumètres calibrés. Cinq "
   "couleurs, de la classe A à transfos jusqu'au numérique transparent. Placé en premier sur chaque piste, il donne aussi un niveau de "
   "départ propre (0 VU = −18 dBFS) pour les plug-ins suivants.",
   "IMAGE",
  ]),
  ('2. Installation', inst('FR', 'RM1982Pre', 'Color', presets_fr(PPR))),
  ('3. Les couleurs', ['TABLE5']),
  ('4. Gain, calibration et mesures', meters_fr('RM1982Pre')),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "<b>1.</b> Réglez <b>GAIN</b> pour que le VU tourne autour de 0 sur les passages normaux (METER OUT). <b>2.</b> Choisissez une couleur. "
   "<b>3.</b> Montez <b>DRIVE</b> jusqu'à entendre la couleur souhaitée : le volume ne bouge pas.",
   "BUL:<b>Voix</b> : 1073, DRIVE +3 à +6 dB : grave plus épais, aigus soyeux.",
   "BUL:<b>Caisse claire, guitare</b> : 512, DRIVE +6 à +12 dB : présence et mordant.",
   "BUL:<b>Basse, nappes</b> : 610 pour la chaleur des lampes.",
  ]),
 ],
 hd5=('Couleur', 'Caractère'),
 rows5=[('1073', 'Classe A à transfos : harmonique 2 à bas niveau puis 3, le fer du transfo épaissit le grave (200-400 Hz), petite bosse 60-100 Hz, aigus soyeux, attaques arrondies.'),
        ('512', 'Ampli op discret et transfo : harmoniques 3 et 5, écrêtage plus dur, présence 2-5 kHz, transitoires rapides.'),
        ('610', 'Lampes : harmonique 2, compression de grille (le gain baisse avant de distordre), chaleur 100 Hz-1,5 kHz, coupure sous 40 Hz et au-dessus de 15 kHz.'),
        ('4000', 'Circuit intégré sans transfo : propre jusqu\'à environ +17 dB au-dessus du 0 VU, puis écrêtage net.'),
        ('32', 'Console numérique : gain 100 % transparent.')],
)
PRE['EN'] = dict(
 sub="Coloured preamp gain stage with VU meters",
 cap="The RM1982Pre panel (rendered from the plug-in code, green colour, default settings, no signal).",
 S=[
  ('1. Overview', [
   "<b>RM1982Pre</b> adds the colour of a <b>console preamp</b> to a track, with a real gain stage and calibrated VU meters. Five colours, from "
   "class A with transformers to transparent digital. Placed first on each track, it also gives a clean starting level (0 VU = −18 dBFS) for "
   "the following plug-ins.",
   "IMAGE",
  ]),
  ('2. Installation', inst('EN', 'RM1982Pre', 'Color', presets_en(PPR))),
  ('3. Colours', ['TABLE5']),
  ('4. Gain, calibration and metering', meters_en('RM1982Pre')),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "<b>1.</b> Set <b>GAIN</b> so the VU sits around 0 on normal passages (METER OUT). <b>2.</b> Pick a colour. <b>3.</b> Raise <b>DRIVE</b> until "
   "you hear the colour you want: the volume does not move.",
   "BUL:<b>Vocals</b>: 1073, DRIVE +3 to +6 dB: thicker lows, silky highs.",
   "BUL:<b>Snare, guitar</b>: 512, DRIVE +6 to +12 dB: presence and bite.",
   "BUL:<b>Bass, pads</b>: 610 for tube warmth.",
  ]),
 ],
 hd5=('Colour', 'Character'),
 rows5=[('1073', 'Class A with transformers: 2nd harmonic at low level then 3rd, transformer iron thickens the lows (200-400 Hz), small 60-100 Hz bump, silky highs, rounded attacks.'),
        ('512', 'Discrete op-amp and transformer: 3rd and 5th harmonics, harder clipping, 2-5 kHz presence, fast transients.'),
        ('610', 'Tubes: 2nd harmonic, grid compression (gain drops before distorting), 100 Hz-1.5 kHz warmth, roll-off below 40 Hz and above 15 kHz.'),
        ('4000', 'Transformerless IC: clean up to about +17 dB above 0 VU, then clean clipping.'),
        ('32', 'Digital console: 100 % transparent gain.')],
)

# ================================================================ RM1982REC
REC = dict(name='RM1982REC', img='rm1982rec_face.png', version='1.6')
REC['FR'] = dict(
 sub="Simulateur de supports d'enregistrement, de la cire au numérique",
 cap="La façade de RM1982REC (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RM1982REC</b> fait passer le son par un <b>support d'enregistrement</b> virtuel : cylindre de cire, disque laqué, bande 1/4\", bande "
   "2\" multipiste, numérique 16 bits ou virgule flottante. Chaque support a sa bande passante, sa saturation, son bruit et sa façon de "
   "réagir aux attaques. Pour vieillir une voix, donner de la bande à une batterie, ou un effet radio ancienne.",
   "IMAGE",
   "<b>DRIVE</b> règle le niveau envoyé dans le support et il est compensé en sortie : seule la couleur change. Comme en vrai, plus de DRIVE "
   "donne plus de saturation et moins de bruit relatif. Chaque support est compensé pour un volume perçu proche. L'animation au centre "
   "rappelle le support choisi, la barre <b>LEVEL</b> montre le niveau par rapport au 0 VU.",
  ]),
  ('2. Installation', inst('FR', 'RM1982REC', 'Color', NOPRE_FR)),
  ('3. Les supports', ['TABLE5']),
  ('4. Réglages', ['TABLE']),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "BUL:<b>Batterie, bus</b> : TAPE 2\", DRIVE +3 à +9 dB : attaques adoucies, grave gonflé, cohésion.",
   "BUL:<b>Voix « années 50 »</b> : TAPE 1/4\", DRIVE +6 dB, NOISE 0.",
   "BUL:<b>Effet gramophone</b> : WAX ou LACQUER, WEAR 30 à 60 %, NOISE +3 à +6 dB.",
   "BUL:<b>Rien que la bande, sans souffle</b> : NOISE au minimum (OFF).",
  ]),
  ('7. Questions fréquentes', [
   "QA:FLOAT ne change rien ?|C'est normal : la virgule flottante est transparente (sortie = entrée). C'est la référence pour comparer.",
   "QA:Latence et écrêtage ?|Latence nulle par défaut ; HQ ajoute 46 échantillons (compensés). Pas d'écrêteur interne, sauf le support "
   "DIGITAL 16 BIT qui écrête durement à 0 dBFS comme un vrai convertisseur.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('DRIVE', '−18 à +18 dB (déf. 0)', 'Niveau dans le support, compensé en sortie.'),
  ('Support', '6 boutons (déf. TAPE 2")', 'Choix du support (§ 3).'),
  ('NOISE', 'OFF (−30) à +12 dB (déf. 0)', 'Bruit du support ; 0 dB = niveau naturel.'),
  ('WEAR', '0 à 100 % (déf. 25)', 'Usure des disques (WAX et LACQUER seulement).'),
  ('CALIB', '−28 à −6 dBFS (déf. −18)', 'Niveau du 0 VU dans le support.'),
  ('OUTPUT', '−12 à +12 dB', 'Volume de sortie.'),
  ('HQ', 'on / off', 'Suréchantillonnage ×2 (46 échantillons de latence).'),
 ],
 hd5=('Support', 'Caractère'),
 rows5=[('WAX (1920)', 'Cire : 200 Hz-4 kHz, résonances du pavillon, fort souffle et bruit de surface, distorsion sur les crêtes. Mono.'),
        ('LACQUER (1935)', 'Disque laqué : 90 Hz-8 kHz, bruit réduit, attaques plus franches ; WEAR = perte d\'aigus et craquements. Mono.'),
        ('TAPE 1/4" (1948)', 'Bande 1/4" : 30 Hz-15 kHz, saturation douce des crêtes, souffle régulier.'),
        ('TAPE 2" (1968)', 'Multipiste 2" : compression naturelle, attaques lissées, bosse vers 55 Hz, saturation riche, souffle plus bas.'),
        ('DIGITAL 16 BIT (1987)', 'Virgule fixe 16 bits : linéaire, dither, écrêtage dur à 0 dBFS (après DRIVE).'),
        ('FLOAT 32 BIT (2000)', 'Virgule flottante : transparent.')],
)
REC['EN'] = dict(
 sub="Recording media simulator, from wax to digital",
 cap="The RM1982REC panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RM1982REC</b> runs the sound through a virtual <b>recording medium</b>: wax cylinder, lacquer disc, 1/4\" tape, 2\" multitrack tape, "
   "16-bit digital or floating point. Each medium has its bandwidth, saturation, noise and way of reacting to attacks. Use it to age a vocal, "
   "put tape on drums, or for an old radio effect.",
   "IMAGE",
   "<b>DRIVE</b> sets the level sent into the medium and is compensated at the output: only the colour changes. As in real life, more DRIVE "
   "gives more saturation and less relative noise. Each medium is compensated for a similar perceived loudness. The centre animation recalls "
   "the chosen medium, the <b>LEVEL</b> bar shows the level relative to 0 VU.",
  ]),
  ('2. Installation', inst('EN', 'RM1982REC', 'Color', NOPRE_EN)),
  ('3. Media', ['TABLE5']),
  ('4. Controls', ['TABLE']),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "BUL:<b>Drums, bus</b>: TAPE 2\", DRIVE +3 to +9 dB: softened attacks, fuller lows, cohesion.",
   "BUL:<b>\"1950s\" vocal</b>: TAPE 1/4\", DRIVE +6 dB, NOISE 0.",
   "BUL:<b>Gramophone effect</b>: WAX or LACQUER, WEAR 30 to 60 %, NOISE +3 to +6 dB.",
   "BUL:<b>Just the tape, no hiss</b>: NOISE fully down (OFF).",
  ]),
  ('7. FAQ', [
   "QA:FLOAT changes nothing?|That is normal: floating point is transparent (output = input). It is the reference to compare with.",
   "QA:Latency and clipping?|Zero latency by default; HQ adds 46 samples (compensated). No internal clipper, except the DIGITAL 16 BIT medium "
   "which hard-clips at 0 dBFS like a real converter.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('DRIVE', '−18 to +18 dB (def. 0)', 'Level into the medium, compensated at the output.'),
  ('Medium', '6 buttons (def. TAPE 2")', 'Medium choice (§ 3).'),
  ('NOISE', 'OFF (−30) to +12 dB (def. 0)', 'Medium noise; 0 dB = natural level.'),
  ('WEAR', '0 to 100 % (def. 25)', 'Disc wear (WAX and LACQUER only).'),
  ('CALIB', '−28 to −6 dBFS (def. −18)', '0 VU level in the medium.'),
  ('OUTPUT', '−12 to +12 dB', 'Output volume.'),
  ('HQ', 'on / off', '×2 oversampling (46 samples of latency).'),
 ],
 hd5=('Medium', 'Character'),
 rows5=[('WAX (1920)', 'Wax: 200 Hz-4 kHz, horn resonances, strong hiss and surface noise, distortion on peaks. Mono.'),
        ('LACQUER (1935)', 'Lacquer disc: 90 Hz-8 kHz, less noise, sharper attacks; WEAR = high-end loss and crackles. Mono.'),
        ('TAPE 1/4" (1948)', '1/4" tape: 30 Hz-15 kHz, soft peak saturation, steady hiss.'),
        ('TAPE 2" (1968)', '2" multitrack: natural compression, smoothed attacks, bump around 55 Hz, rich saturation, lower hiss.'),
        ('DIGITAL 16 BIT (1987)', '16-bit fixed point: linear, dither, hard clipping at 0 dBFS (after DRIVE).'),
        ('FLOAT 32 BIT (2000)', 'Floating point: transparent.')],
)

# ================================================================ RM1982Sat
PSA = ("<b>Edge Rounder</b>, <b>Snare Explode</b>, <b>Mid Bite</b>, <b>The Kick U Want</b>, <b>Try this on your Rooms</b>, "
       "<b>Rock n' Roll Vox</b>")
SAT = dict(name='RM1982Sat', img='rm1982sat_face.png', version='1.5')
SAT['FR'] = dict(
 sub="Saturation analogique, 5 styles",
 cap="La façade de RM1982Sat (rendu par le code du plug-in, couleur verte, réglages par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RM1982Sat</b> est une saturation analogique à cinq styles, de la chaleur à peine audible à la distorsion franche avec FURY. Chaque "
   "style réagit à la dynamique : sa polarisation bouge avec le niveau, comme un vrai circuit qu'on pousse. Filtres avant et après la "
   "saturation, MIX pour la saturation parallèle et compensation automatique du volume.",
   "IMAGE",
   "<b>Chaîne</b> : entrée → LOW CUT (et BUMP) → TONE → DRIVE (+ FURY) → saturation du style → AUTO → HIGH CUT → OUTPUT → MIX avec le sec → "
   "écrêteur caché 0 dBFS. Vumètres et crête-mètre comme sur RM1982Pre (CALIB, METER IN / DRIVE / OUT, AES17 +3). Latence nulle ; HQ = "
   "suréchantillonnage ×2 (46 échantillons de latence).",
  ]),
  ('2. Installation', inst('FR', 'RM1982Sat', 'Color', presets_fr(PSA))),
  ('3. Les styles', ['TABLE5']),
  ('4. Réglages', ['TABLE']),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "<b>1.</b> Choisissez un style, AUTO allumé. <b>2.</b> Montez <b>DRIVE</b> : le volume reste à peu près constant, seule la saturation "
   "augmente. <b>3.</b> Façonnez avec TONE (avant) et HIGH CUT (après). <b>4.</b> Baissez MIX pour une saturation parallèle.",
   "BUL:<b>Basse ou grosse caisse</b> : <b>MELLOW</b> allumé : seul ce qui est au-dessus de 220 Hz sature, le grave reste propre et à son niveau.",
   "BUL:<b>Caisse claire qui explose</b> : TRIODE ou PENTODE, DRIVE +12 à +18 dB, MIX 50 %.",
   "BUL:<b>Distorsion assumée</b> : FURY (+20 dB) puis HIGH CUT vers 6 à 8 kHz avec STEEP pour calmer l'aigu.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('DRIVE', '−6 à +30 dB (déf. +6)', 'Niveau envoyé dans le circuit ; LED SAT quand il sature.'),
  ('FURY', 'on / off', '+20 dB de drive en plus.'),
  ('AUTO', 'on / off (déf. on)', 'Garde un sinus à 0 VU au même niveau quel que soit le drive.'),
  ('LOW CUT / BUMP', 'OFF à 2 kHz', 'Coupe-bas avant la saturation ; BUMP = bosse résonante à la fréquence de coupure.'),
  ('TONE', 'DARK à BRIGHT (déf. FLAT)', 'Bascule grave / aigu avant la saturation.'),
  ('HIGH CUT / STEEP', '1 kHz à OFF', 'Coupe-haut après la saturation, 6 dB/oct ou 30 dB/oct (STEEP).'),
  ('OUTPUT', '−24 à +24 dB', 'Volume de sortie.'),
  ('MIX', '0 à 100 % (déf. 100)', 'Sec / saturé.'),
  ('CALIB', '−28 à −6 dBFS (déf. −18)', 'Niveau qui donne 0 VU.'),
  ('METER, HQ, AES17 +3', 'boutons', 'Point de mesure (IN, DRIVE, OUT), suréchantillonnage, +3 dB au RMS.'),
  ('MELLOW', 'on / off', 'Seules les fréquences au-dessus de 220 Hz saturent.'),
 ],
 hd5=('Style', 'Caractère'),
 rows5=[('SILK', 'Lampe de préampli de magnéto, douce ; les aigus saturent tout en douceur.'),
        ('IRON', 'Transfo de console : le grave sature en premier, haut aéré.'),
        ('GERMANIUM', 'Transistors au germanium : doux, granuleux, médiums concentrés, grave dense.'),
        ('TRIODE', 'Harmoniques paires : chaud et percutant.'),
        ('PENTODE', 'Harmoniques impaires : plus mordant.')],
)
SAT['EN'] = dict(
 sub="Analogue saturation, 5 styles",
 cap="The RM1982Sat panel (rendered from the plug-in code, green colour, default settings, no signal).",
 S=[
  ('1. Overview', [
   "<b>RM1982Sat</b> is a five-style analogue saturation, from barely audible warmth to full distortion with FURY. Each style reacts to "
   "dynamics: its bias moves with the level, like a real circuit being pushed. Filters before and after the saturation, MIX for parallel "
   "saturation and automatic level compensation.",
   "IMAGE",
   "<b>Chain</b>: input → LOW CUT (and BUMP) → TONE → DRIVE (+ FURY) → style saturation → AUTO → HIGH CUT → OUTPUT → MIX with the dry → hidden "
   "0 dBFS clipper. VU and peak meters as on RM1982Pre (CALIB, METER IN / DRIVE / OUT, AES17 +3). Zero latency; HQ = ×2 oversampling "
   "(46 samples of latency).",
  ]),
  ('2. Installation', inst('EN', 'RM1982Sat', 'Color', presets_en(PSA))),
  ('3. Styles', ['TABLE5']),
  ('4. Controls', ['TABLE']),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "<b>1.</b> Pick a style, AUTO on. <b>2.</b> Raise <b>DRIVE</b>: the volume stays roughly constant, only the saturation grows. <b>3.</b> Shape "
   "with TONE (before) and HIGH CUT (after). <b>4.</b> Lower MIX for parallel saturation.",
   "BUL:<b>Bass or kick</b>: <b>MELLOW</b> on: only what is above 220 Hz saturates, the lows stay clean and at their level.",
   "BUL:<b>Exploding snare</b>: TRIODE or PENTODE, DRIVE +12 to +18 dB, MIX 50 %.",
   "BUL:<b>Full distortion</b>: FURY (+20 dB) then HIGH CUT around 6 to 8 kHz with STEEP to tame the highs.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('DRIVE', '−6 to +30 dB (def. +6)', 'Level sent into the circuit; SAT LED when it saturates.'),
  ('FURY', 'on / off', '+20 dB of extra drive.'),
  ('AUTO', 'on / off (def. on)', 'Keeps a 0 VU sine at the same level whatever the drive.'),
  ('LOW CUT / BUMP', 'OFF to 2 kHz', 'Low cut before the saturation; BUMP = resonant bump at the cut frequency.'),
  ('TONE', 'DARK to BRIGHT (def. FLAT)', 'Low / high tilt before the saturation.'),
  ('HIGH CUT / STEEP', '1 kHz to OFF', 'High cut after the saturation, 6 dB/oct or 30 dB/oct (STEEP).'),
  ('OUTPUT', '−24 to +24 dB', 'Output volume.'),
  ('MIX', '0 to 100 % (def. 100)', 'Dry / saturated.'),
  ('CALIB', '−28 to −6 dBFS (def. −18)', 'Level that reads 0 VU.'),
  ('METER, HQ, AES17 +3', 'buttons', 'Metering point (IN, DRIVE, OUT), oversampling, +3 dB RMS.'),
  ('MELLOW', 'on / off', 'Only frequencies above 220 Hz saturate.'),
 ],
 hd5=('Style', 'Character'),
 rows5=[('SILK', 'Tape-preamp tube, smooth; the highs saturate gently.'),
        ('IRON', 'Console transformer: the lows saturate first, airy top.'),
        ('GERMANIUM', 'Germanium transistors: soft, sputtery, focused mids, weighty lows.'),
        ('TRIODE', 'Even harmonics: warm and punchy.'),
        ('PENTODE', 'Odd harmonics: harder edge.')],
)

ALL = "Tous les potards sont saisissables (double-clic sur le potard ou clic sur sa valeur) ; <b>off</b> accepté là où le réglage a une position OFF."
ALL_EN = "Every knob is typable (double-click the knob or click its value); <b>off</b> accepted where the control has an OFF position."
for n in ('RMdeResLive', 'RM1982Bass', 'RM1982Inflat', 'RM1982Pre', 'RM1982REC', 'RM1982Sat'):
    KB[n] = (ALL, ALL_EN)
KB['RMtonalGE9'] = ("Faders et potards saisissables (clic sur la valeur) ; TUNING accepte un nom de note (<b>C</b>, <b>F#</b>, <b>Bb</b>).",
                    "Faders and knobs are typable (click the value); TUNING accepts a note name (<b>C</b>, <b>F#</b>, <b>Bb</b>).")
TM.update({
 'RMdeResLive': ('', ''), 'RMtonalGE9': ('', ''), 'RM1982Bass': ('', ''), 'RM1982REC': ('', ''), 'RM1982Sat': ('', ''),
 'RM1982Inflat': ("Oxford Inflator est une marque de Sonnox Ltd.", "Oxford Inflator is a trademark of Sonnox Ltd."),
 'RM1982Pre': ("Les numéros des couleurs et les noms cités dans les presets (SSL, Neve, API, Universal Audio, Behringer…) appartiennent à leurs propriétaires respectifs.",
               "Colour numbers and names in the presets (SSL, Neve, API, Universal Audio, Behringer…) belong to their respective owners."),
})

if __name__ == '__main__':
    for P in (DL, GE, BA, INF, PRE, REC, SAT):
        for lang in ('FR', 'EN'): print(build(P, lang))
