# Manuels RM1982chorus, RM1982flanger, RM1982phaser, RMfreqshifter, RM1982Delay, RM90X (FR / EN)
# python3 make_manual_modrev.py (dans plugins/) ; mise en page et textes communs de make_manual_dyn.py
from make_manual_dyn import KB, TM, build
from make_manual_dyn2 import presets_fr, presets_en
from make_manual_dyn3 import NOPRE_FR, NOPRE_EN
from make_manual_eqcol1 import inst, ALL, ALL_EN

SYNC_FR = ("<b>SYNC</b> cale le LFO sur le tempo du projet ; RATE devient alors une valeur de note (8 mesures à 1/32) et le LFO suit la "
           "position de lecture. La LED <b>LFO</b> clignote au rythme de la modulation.")
SYNC_EN = ("<b>SYNC</b> locks the LFO to the project tempo; RATE then becomes a note value (8 bars to 1/32) and the LFO follows the play "
           "position. The <b>LFO</b> LED blinks with the modulation.")

# ================================================================ RM1982chorus
PCH = ("<b>Subtle Widen</b>, <b>80s Clean Guitar</b>, <b>Analog Synth I</b> et <b>II</b>, <b>Lush Pad</b>, <b>String Ensemble</b>, "
       "<b>Vocal Thickener</b>, <b>Bass Chorus</b>, <b>Pure Vibrato</b>, <b>Seasick Warble</b>")
CH = dict(name='RM1982chorus', img='rm1982chorus_face.png', version='1.4')
CH['FR'] = dict(
 sub="Chorus multivoix de la série 1982",
 cap="La façade de RM1982chorus (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RM1982chorus</b> est un chorus classique : jusqu'à 4 voix par côté, chacune un court délai modulé par son propre LFO, mélangées au "
   "son sec. Il épaissit une guitare claire, élargit un synthé ou une nappe, double légèrement une voix. Avec MIX à 100 %, il devient un vibrato.",
   "IMAGE",
   "Chaque voix a sa phase de LFO et un délai un peu plus long que la précédente ; STEREO écarte les LFO gauche et droit. Latence nulle.",
  ]),
  ('2. Installation', inst('FR', 'RM1982chorus', 'Modulation', presets_fr(PCH))),
  ('3. Réglages', ['TABLE', SYNC_FR]),
  ('4. Souris et clavier', None),
  ('5. Bien démarrer', [
   "BUL:<b>Guitare claire années 80</b> : RATE 0,5 à 1 Hz, DEPTH 40 à 60 %, VOICES 2, MIX 40 à 50 %.",
   "BUL:<b>Nappe, cordes</b> : VOICES 3 ou 4, RATE lent, STEREO 80 à 100 %.",
   "BUL:<b>Vibrato</b> : MIX 100 %, VOICES 1, DEPTH 30 à 50 % (preset Pure Vibrato).",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('RATE', '0,05 à 5 Hz (déf. 0,6)', 'Vitesse du LFO (ou valeur de note avec SYNC).'),
  ('DEPTH', '0 à 100 % (déf. 40)', 'Profondeur de la modulation, jusqu\'à ±4 ms.'),
  ('DELAY', '5 à 30 ms (déf. 12)', 'Délai de base des voix.'),
  ('VOICES', '1 à 4 (déf. 2)', 'Nombre de voix par côté.'),
  ('STEREO', '0 à 100 % (déf. 70)', 'Écart entre les LFO gauche et droit.'),
  ('MIX', '0 à 100 % (déf. 50)', 'Sec / chorus.'),
  ('SYNC', 'on / off', 'LFO calé sur le tempo.'),
 ],
)
CH['EN'] = dict(
 sub="Multi-voice chorus from the 1982 series",
 cap="The RM1982chorus panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RM1982chorus</b> is a classic chorus: up to 4 voices per side, each a short delay modulated by its own LFO, blended with the dry sound. "
   "It thickens a clean guitar, widens a synth or pad, lightly doubles a vocal. With MIX at 100 % it becomes a vibrato.",
   "IMAGE",
   "Each voice has its own LFO phase and a slightly longer delay than the previous one; STEREO spreads the left and right LFOs. Zero latency.",
  ]),
  ('2. Installation', inst('EN', 'RM1982chorus', 'Modulation', presets_en(PCH.replace(' et ', ' and ')))),
  ('3. Controls', ['TABLE', SYNC_EN]),
  ('4. Mouse and keyboard', None),
  ('5. Getting started', [
   "BUL:<b>80s clean guitar</b>: RATE 0.5 to 1 Hz, DEPTH 40 to 60 %, VOICES 2, MIX 40 to 50 %.",
   "BUL:<b>Pad, strings</b>: VOICES 3 or 4, slow RATE, STEREO 80 to 100 %.",
   "BUL:<b>Vibrato</b>: MIX 100 %, VOICES 1, DEPTH 30 to 50 % (Pure Vibrato preset).",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('RATE', '0.05 to 5 Hz (def. 0.6)', 'LFO speed (or note value with SYNC).'),
  ('DEPTH', '0 to 100 % (def. 40)', 'Modulation depth, up to ±4 ms.'),
  ('DELAY', '5 to 30 ms (def. 12)', 'Base delay of the voices.'),
  ('VOICES', '1 to 4 (def. 2)', 'Number of voices per side.'),
  ('STEREO', '0 to 100 % (def. 70)', 'Spread between left and right LFOs.'),
  ('MIX', '0 to 100 % (def. 50)', 'Dry / chorus.'),
  ('SYNC', 'on / off', 'LFO locked to the tempo.'),
 ],
)

# ================================================================ RM1982flanger
PFL = ("<b>Jet Plane</b>, <b>Tape Flange</b>, <b>Metallic Resonance</b>, <b>Negative Hollow</b>, <b>Subtle Guitar Sweep</b>, "
       "<b>Drum Swoosh 2 Bars</b>, <b>Wide Chorus Flange</b>, <b>Zapper</b>, <b>Vocal Sweep</b>, <b>Stereo Spinner</b>")
FL = dict(name='RM1982flanger', img='rm1982flanger_face.png', version='1.4')
FL['FR'] = dict(
 sub="Flanger façon bande de la série 1982",
 cap="La façade de RM1982flanger (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RM1982flanger</b> recrée le son du flanger à bande : un délai très court modulé, mélangé au son sec, qui crée un filtre en peigne "
   "balayé (le fameux « avion à réaction »). Avec la réinjection (FEEDBACK), le son devient métallique et résonant.",
   "IMAGE",
   "Le balayage couvre jusqu'à ±3 octaves autour de MANUAL ; la réinjection peut être positive (résonance) ou négative (son creux). Latence nulle.",
  ]),
  ('2. Installation', inst('FR', 'RM1982flanger', 'Modulation', presets_fr(PFL))),
  ('3. Réglages', ['TABLE', SYNC_FR]),
  ('4. Souris et clavier', None),
  ('5. Bien démarrer', [
   "BUL:<b>Avion à réaction</b> : RATE 0,1 à 0,2 Hz, DEPTH 80 %, FEEDBACK +60 à +80 %, MIX 50 %.",
   "BUL:<b>Batterie qui « souffle »</b> : SYNC sur 2 mesures, DEPTH 60 %, FEEDBACK +40 % (preset Drum Swoosh 2 Bars).",
   "BUL:<b>Son creux</b> : FEEDBACK négatif (−50 à −80 %).",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('RATE', '0,02 à 10 Hz (déf. 0,25)', 'Vitesse du LFO (ou valeur de note avec SYNC).'),
  ('DEPTH', '0 à 100 % (déf. 60)', 'Étendue du balayage, jusqu\'à ±3 octaves autour de MANUAL.'),
  ('MANUAL', '0,1 à 10 ms (déf. 2)', 'Délai central.'),
  ('FEEDBACK', '−95 à +95 % (déf. +50)', 'Réinjection : positive = résonant, négative = creux.'),
  ('STEREO', '0 à 180° (déf. 90)', 'Décalage du LFO entre gauche et droite.'),
  ('MIX', '0 à 100 % (déf. 50)', 'Sec / traité (50 % = peigne le plus marqué).'),
  ('SYNC', 'on / off', 'LFO calé sur le tempo.'),
 ],
)
FL['EN'] = dict(
 sub="Tape-style flanger from the 1982 series",
 cap="The RM1982flanger panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RM1982flanger</b> recreates the tape flanger sound: a very short modulated delay blended with the dry sound, creating a swept comb "
   "filter (the famous \"jet plane\"). With feedback, the sound turns metallic and resonant.",
   "IMAGE",
   "The sweep covers up to ±3 octaves around MANUAL; feedback can be positive (resonance) or negative (hollow sound). Zero latency.",
  ]),
  ('2. Installation', inst('EN', 'RM1982flanger', 'Modulation', presets_en(PFL))),
  ('3. Controls', ['TABLE', SYNC_EN]),
  ('4. Mouse and keyboard', None),
  ('5. Getting started', [
   "BUL:<b>Jet plane</b>: RATE 0.1 to 0.2 Hz, DEPTH 80 %, FEEDBACK +60 to +80 %, MIX 50 %.",
   "BUL:<b>Swooshing drums</b>: SYNC on 2 bars, DEPTH 60 %, FEEDBACK +40 % (Drum Swoosh 2 Bars preset).",
   "BUL:<b>Hollow sound</b>: negative FEEDBACK (−50 to −80 %).",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('RATE', '0.02 to 10 Hz (def. 0.25)', 'LFO speed (or note value with SYNC).'),
  ('DEPTH', '0 to 100 % (def. 60)', 'Sweep range, up to ±3 octaves around MANUAL.'),
  ('MANUAL', '0.1 to 10 ms (def. 2)', 'Centre delay.'),
  ('FEEDBACK', '−95 to +95 % (def. +50)', 'Feedback: positive = resonant, negative = hollow.'),
  ('STEREO', '0 to 180° (def. 90)', 'LFO offset between left and right.'),
  ('MIX', '0 to 100 % (def. 50)', 'Dry / processed (50 % = deepest comb).'),
  ('SYNC', 'on / off', 'LFO locked to the tempo.'),
 ],
)

# ================================================================ RM1982phaser
PPH = ("<b>Vintage 4-Stage</b>, <b>4-Stage Feedback</b>, <b>Slow Pad Sweep</b>, <b>Funky Keys</b>, <b>Electric Piano Stereo</b>, "
       "<b>Deep 12-Stage</b>, <b>Stereo Bi-Phase</b>, <b>Vocal Air</b>, <b>Tempo Pulse 1/4</b>, <b>Resonant Chirp</b>")
PH = dict(name='RM1982phaser', img='rm1982phaser_face.png', version='1.4')
PH['FR'] = dict(
 sub="Phaser à étages passe-tout de la série 1982",
 cap="La façade de RM1982phaser (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RM1982phaser</b> est un phaser classique : une chaîne de 2 à 12 étages passe-tout balayés, mélangée au son sec, qui creuse des encoches "
   "mobiles dans le spectre. Plus doux et plus « liquide » qu'un flanger : idéal sur piano électrique, clavinet, guitare funk ou nappe.",
   "IMAGE",
   "Le balayage couvre jusqu'à ±2 octaves autour de CENTER. Chaque paire d'étages ajoute une encoche ; MIX à 50 % donne les encoches les "
   "plus profondes. Latence nulle.",
  ]),
  ('2. Installation', inst('FR', 'RM1982phaser', 'Modulation', presets_fr(PPH))),
  ('3. Réglages', ['TABLE', SYNC_FR]),
  ('4. Souris et clavier', None),
  ('5. Bien démarrer', [
   "BUL:<b>Phaser vintage 4 étages</b> : STAGES 4, RATE 0,3 à 0,6 Hz, FEEDBACK 0 à +30 %, MIX 50 %.",
   "BUL:<b>Piano électrique en stéréo</b> : STEREO 90 à 180°, RATE lent.",
   "BUL:<b>Effet rythmique</b> : SYNC sur 1/4 ou 1/8, FEEDBACK +50 % (preset Tempo Pulse 1/4).",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('RATE', '0,02 à 10 Hz (déf. 0,4)', 'Vitesse du LFO (ou valeur de note avec SYNC).'),
  ('DEPTH', '0 à 100 % (déf. 70)', 'Étendue du balayage, jusqu\'à ±2 octaves autour de CENTER.'),
  ('CENTER', '100 Hz à 4 kHz (déf. 800)', 'Centre du balayage.'),
  ('FEEDBACK', '−95 à +95 % (déf. +40)', 'Réinjection : accentue les encoches.'),
  ('STAGES', '2, 4, 6, 8, 10, 12 (déf. 4)', 'Nombre d\'étages passe-tout.'),
  ('STEREO', '0 à 180° (déf. 90)', 'Décalage du LFO entre gauche et droite.'),
  ('MIX', '0 à 100 % (déf. 50)', 'Sec / traité.'),
  ('SYNC', 'on / off', 'LFO calé sur le tempo.'),
 ],
)
PH['EN'] = dict(
 sub="All-pass stage phaser from the 1982 series",
 cap="The RM1982phaser panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RM1982phaser</b> is a classic phaser: a chain of 2 to 12 swept all-pass stages, blended with the dry sound, carving moving notches in "
   "the spectrum. Softer and more \"liquid\" than a flanger: ideal on electric piano, clavinet, funk guitar or pad.",
   "IMAGE",
   "The sweep covers up to ±2 octaves around CENTER. Each pair of stages adds a notch; MIX at 50 % gives the deepest notches. Zero latency.",
  ]),
  ('2. Installation', inst('EN', 'RM1982phaser', 'Modulation', presets_en(PPH))),
  ('3. Controls', ['TABLE', SYNC_EN]),
  ('4. Mouse and keyboard', None),
  ('5. Getting started', [
   "BUL:<b>Vintage 4-stage phaser</b>: STAGES 4, RATE 0.3 to 0.6 Hz, FEEDBACK 0 to +30 %, MIX 50 %.",
   "BUL:<b>Stereo electric piano</b>: STEREO 90 to 180°, slow RATE.",
   "BUL:<b>Rhythmic effect</b>: SYNC on 1/4 or 1/8, FEEDBACK +50 % (Tempo Pulse 1/4 preset).",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('RATE', '0.02 to 10 Hz (def. 0.4)', 'LFO speed (or note value with SYNC).'),
  ('DEPTH', '0 to 100 % (def. 70)', 'Sweep range, up to ±2 octaves around CENTER.'),
  ('CENTER', '100 Hz to 4 kHz (def. 800)', 'Sweep centre.'),
  ('FEEDBACK', '−95 to +95 % (def. +40)', 'Feedback: emphasises the notches.'),
  ('STAGES', '2, 4, 6, 8, 10, 12 (def. 4)', 'Number of all-pass stages.'),
  ('STEREO', '0 to 180° (def. 90)', 'LFO offset between left and right.'),
  ('MIX', '0 to 100 % (def. 50)', 'Dry / processed.'),
  ('SYNC', 'on / off', 'LFO locked to the tempo.'),
 ],
)

# ================================================================ RMfreqshifter
FS = dict(name='RMfreqshifter', img='rmfreqshifter_face.png', version='1.3')
FS['FR'] = dict(
 sub="Décaleur de fréquence",
 cap="La façade de RMfreqshifter (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RMfreqshifter</b> déplace <b>toutes les fréquences du même nombre de hertz</b>, vers le haut ou vers le bas. Contrairement à un "
   "changement de hauteur, les rapports entre harmoniques sont cassés : quelques hertz donnent un léger désaccord ou un effet de phase, "
   "des centaines de hertz un son métallique et dissonant.",
   "IMAGE",
   "Transformée de Hilbert à filtres IIR : <b>latence nulle</b>. Le grand afficheur montre le décalage ; la barre au-dessus sa position "
   "entre −5 et +5 kHz.",
  ]),
  ('2. Installation', inst('FR', 'RMfreqshifter', 'Modulation', NOPRE_FR)),
  ('3. Réglages', ['TABLE']),
  ('4. Souris et clavier', [
   "BUL:<b>Glisser</b> sur l'afficheur : change le décalage (résolution fine autour de 0 Hz), Maj = réglage fin.",
   "BUL:<b>Ctrl-clic</b> : 0 Hz. <b>Double-clic</b> : saisie au clavier (120, −35.5, 1.2k).",
   "BUL:Double-clic sur le nom du plug-in : vert ou orange. Coin de la fenêtre : taille de la façade.",
  ]),
  ('5. Bien démarrer', [
   "BUL:<b>Effet de phase « barber pole »</b> : SHIFT 0,2 à 2 Hz, MIX 50 %.",
   "BUL:<b>Élargir une voix ou un synthé</b> : SHIFT 3 à 10 Hz sur une copie panoramiquée.",
   "BUL:<b>Son métallique, robotique</b> : SHIFT ±100 à ±500 Hz, MIX 100 %.",
   "BUL:<b>Casser une boucle de réinjection</b> (larsen, delay) : quelques hertz dans la boucle suffisent.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('SHIFT', '−5 à +5 kHz (déf. 0)', 'Décalage de toutes les fréquences, en hertz.'),
  ('MIX', '0 à 100 % (déf. 100)', 'Sec / décalé ; vers 50 % avec de petits décalages = effets de phase.'),
 ],
)
FS['EN'] = dict(
 sub="Frequency shifter",
 cap="The RMfreqshifter panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RMfreqshifter</b> moves <b>every frequency by the same number of hertz</b>, up or down. Unlike a pitch shift, harmonic relationships "
   "are broken: a few hertz give a slight detune or phasing, hundreds of hertz a metallic, dissonant sound.",
   "IMAGE",
   "IIR Hilbert transformer: <b>zero latency</b>. The big display shows the shift; the bar above shows its position between −5 and +5 kHz.",
  ]),
  ('2. Installation', inst('EN', 'RMfreqshifter', 'Modulation', NOPRE_EN)),
  ('3. Controls', ['TABLE']),
  ('4. Mouse and keyboard', [
   "BUL:<b>Drag</b> on the display: changes the shift (fine resolution around 0 Hz), Shift = fine adjustment.",
   "BUL:<b>Ctrl-click</b>: 0 Hz. <b>Double-click</b>: keyboard entry (120, −35.5, 1.2k).",
   "BUL:Double-click the plug-in name: green or orange. Window corner: panel size.",
  ]),
  ('5. Getting started', [
   "BUL:<b>\"Barber pole\" phasing</b>: SHIFT 0.2 to 2 Hz, MIX 50 %.",
   "BUL:<b>Widen a vocal or synth</b>: SHIFT 3 to 10 Hz on a panned copy.",
   "BUL:<b>Metallic, robotic sound</b>: SHIFT ±100 to ±500 Hz, MIX 100 %.",
   "BUL:<b>Break a feedback loop</b> (howl, delay): a few hertz inside the loop are enough.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('SHIFT', '−5 to +5 kHz (def. 0)', 'Shift of every frequency, in hertz.'),
  ('MIX', '0 to 100 % (def. 100)', 'Dry / shifted; around 50 % with small shifts = phasing effects.'),
 ],
)

# ================================================================ RM1982Delay
DLY = dict(name='RM1982Delay', img='rm1982delay_face.png', version='1.3')
DLY['FR'] = dict(
 sub="Delay multi-modèle à 6 répétitions (multi-tap)",
 cap="La façade de RM1982Delay (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RM1982Delay</b> réunit <b>23 caractères de delay</b>, de la bande des années 40 aux lignes téléphoniques, et jusqu'à <b>6 répétitions "
   "(taps)</b> indépendantes, chacune avec son temps, sa réinjection, ses filtres, sa modulation, son usure et son panoramique. Du simple écho "
   "au rythme complexe en stéréo.",
   "IMAGE",
   "En haut : le <b>modèle</b> (flèches ou clic sur le nom), les 6 taps et <b>MIX</b>. Le fader <b>ALL TAPS</b> règle le volume de toutes les "
   "répétitions (pas du son sec). En bas : les réglages du tap sélectionné. Latence nulle.",
   "Réglage d'usine : modèle Clean Delay, tap 1 sur 1/16 (allumé), taps 2 à 6 prêts mais éteints (1/16 + 20 ms, 1/8, 1/8 + 20 ms, "
   "1/4 + 30 ms, 1/4).",
  ]),
  ('2. Installation', inst('FR', 'RM1982Delay', 'Reverb', presets_fr("<b>Slapback Rockabilly</b>, <b>Dotted Eighth Echo</b>, <b>Vocal Throw 1/4</b>, <b>Ping Pong 1/8</b>, <b>Bucket Brigade 1/4</b>, <b>Dark Analog Wash</b>, <b>80s Digital Lead</b>, <b>Old Radio Echo</b>, <b>Doubler ADT</b>, <b>Haas Widener</b>, <b>Tape Runaway</b>, <b>Dub Delay</b>"))),
  ('3. Les modèles', ['TABLE5']),
  ('4. Les taps', [
   "BUL:<b>Clic</b> sur un tap : le sélectionner pour le régler. <b>Double-clic</b> (ou le bouton <b>ON</b>) : l'allumer ou l'éteindre.",
   "BUL:<b>SYNC</b> (OFF, 1/32 à 1/1, triolets T, pointés D) et <b>TIME</b> (0 à 2000 ms) <b>s'additionnent</b> : 1/16 + 20 ms décale "
   "légèrement la répétition par rapport à la grille. Le total s'affiche à côté de TIME.",
   "BUL:<b>VINTAGE</b> allumé : chaque répétition repasse dans la couleur du modèle et les filtres (de plus en plus sombre et sale). Éteint : la "
   "couleur est appliquée une fois, toutes les répétitions sont identiques.",
   "BUL:<b>INPUT</b> : le tap reçoit L, L+R ou R, pratique pour un ping-pong.",
   'TABLE',
  ]),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "BUL:<b>Écho de bande</b> : modèle Classic Tape, tap 1 sur 1/4 ou 1/8D, FEEDBACK 30 à 50 %, VINTAGE allumé, MIX 20 à 30 %.",
   "BUL:<b>Ping-pong</b> : tap 1 INPUT L, PAN gauche, 1/8 ; tap 2 INPUT R, PAN droite, 1/4 ; FEEDBACK 30 % sur les deux.",
   "BUL:<b>Élargir une voix</b> (effet Haas) : deux taps sans SYNC, TIME 12 et 18 ms, panoramiqués à l'opposé, FEEDBACK 0, MIX bas.",
   "BUL:<b>Effet téléphone / radio</b> : catégorie LO-FI, MIX 100 % avec un tap à 0 ms.",
  ]),
 ],
 hd=('Réglage du tap', 'Plage', 'Effet'),
 rows=[
  ('SYNC + TIME', 'OFF … 1/1 ; 0–2000 ms', 'Temps de la répétition (les deux s\'additionnent).'),
  ('FEEDBACK', '0 à 110 %', 'Réinjection ; au-dessus de 100 %, l\'écho s\'emballe (à doser).'),
  ('LOW CUT / HIGH CUT', '20 Hz–1 kHz / 1–20 kHz', 'Filtres de la répétition.'),
  ('MOD', '0 à 200 % (déf. 100)', 'Pleurage et scintillement (wow / flutter) du modèle.'),
  ('AGE', '0 à 200 % (déf. 100)', 'Usure : saturation et souffle du modèle.'),
  ('PAN', 'L100 à R100', 'Panoramique du tap.'),
  ('VOLUME', '−60 à +6 dB', 'Volume du tap (à 0 dB, un tap sort à −6 dB).'),
 ],
 hd5=('Famille', 'Modèles'),
 rows5=[('TAPE', 'Lo-Fi Tape, Fat Tape, Gritty Tape, Antique Tape, Classic Tape, Studio Tape, Retro Tape.'),
        ('ANALOG', 'Analog Stomp, Fat Bucket, Dark Analog, Soft Delay, Electrostatic, Hose Delay.'),
        ('DIGITAL', '80s PCM, Gritty PCM, Clean Delay, Chorus Delay 1, 2 et 3.'),
        ('LO-FI', 'Modern Radio, Vintage Radio, Phone Line 1, Phone Line 2.')],
)
DLY['EN'] = dict(
 sub="Multi-model delay with 6 taps",
 cap="The RM1982Delay panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RM1982Delay</b> brings together <b>23 delay characters</b>, from 1940s tape to telephone lines, and up to <b>6 independent taps</b>, each "
   "with its own time, feedback, filters, modulation, wear and pan. From a simple echo to a complex stereo rhythm.",
   "IMAGE",
   "At the top: the <b>model</b> (arrows or click the name), the 6 taps and <b>MIX</b>. The <b>ALL TAPS</b> fader sets the volume of every "
   "repeat (not the dry sound). At the bottom: the settings of the selected tap. Zero latency.",
   "Factory setting: Clean Delay model, tap 1 on 1/16 (on), taps 2 to 6 ready but off (1/16 + 20 ms, 1/8, 1/8 + 20 ms, 1/4 + 30 ms, 1/4).",
  ]),
  ('2. Installation', inst('EN', 'RM1982Delay', 'Reverb', presets_en("<b>Slapback Rockabilly</b>, <b>Dotted Eighth Echo</b>, <b>Vocal Throw 1/4</b>, <b>Ping Pong 1/8</b>, <b>Bucket Brigade 1/4</b>, <b>Dark Analog Wash</b>, <b>80s Digital Lead</b>, <b>Old Radio Echo</b>, <b>Doubler ADT</b>, <b>Haas Widener</b>, <b>Tape Runaway</b>, <b>Dub Delay</b>"))),
  ('3. Models', ['TABLE5']),
  ('4. Taps', [
   "BUL:<b>Click</b> a tap: select it to edit it. <b>Double-click</b> (or the <b>ON</b> button): turn it on or off.",
   "BUL:<b>SYNC</b> (OFF, 1/32 to 1/1, triplets T, dotted D) and <b>TIME</b> (0 to 2000 ms) <b>add up</b>: 1/16 + 20 ms shifts the repeat "
   "slightly off the grid. The total is shown next to TIME.",
   "BUL:<b>VINTAGE</b> on: each repeat goes back through the model colour and filters (darker and dirtier each time). Off: the colour is "
   "applied once, all repeats are identical.",
   "BUL:<b>INPUT</b>: the tap receives L, L+R or R, handy for ping-pong.",
   'TABLE',
  ]),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "BUL:<b>Tape echo</b>: Classic Tape model, tap 1 on 1/4 or 1/8D, FEEDBACK 30 to 50 %, VINTAGE on, MIX 20 to 30 %.",
   "BUL:<b>Ping-pong</b>: tap 1 INPUT L, PAN left, 1/8; tap 2 INPUT R, PAN right, 1/4; FEEDBACK 30 % on both.",
   "BUL:<b>Widen a vocal</b> (Haas effect): two taps without SYNC, TIME 12 and 18 ms, panned opposite, FEEDBACK 0, low MIX.",
   "BUL:<b>Telephone / radio effect</b>: LO-FI family, MIX 100 % with a tap at 0 ms.",
  ]),
 ],
 hd=('Tap control', 'Range', 'Effect'),
 rows=[
  ('SYNC + TIME', 'OFF … 1/1; 0–2000 ms', 'Repeat time (both add up).'),
  ('FEEDBACK', '0 to 110 %', 'Feedback; above 100 % the echo runs away (use with care).'),
  ('LOW CUT / HIGH CUT', '20 Hz–1 kHz / 1–20 kHz', 'Repeat filters.'),
  ('MOD', '0 to 200 % (def. 100)', 'Model wow and flutter.'),
  ('AGE', '0 to 200 % (def. 100)', 'Wear: model saturation and hiss.'),
  ('PAN', 'L100 to R100', 'Tap pan.'),
  ('VOLUME', '−60 to +6 dB', 'Tap volume (at 0 dB, a tap comes out at −6 dB).'),
 ],
 hd5=('Family', 'Models'),
 rows5=[('TAPE', 'Lo-Fi Tape, Fat Tape, Gritty Tape, Antique Tape, Classic Tape, Studio Tape, Retro Tape.'),
        ('ANALOG', 'Analog Stomp, Fat Bucket, Dark Analog, Soft Delay, Electrostatic, Hose Delay.'),
        ('DIGITAL', '80s PCM, Gritty PCM, Clean Delay, Chorus Delay 1, 2 and 3.'),
        ('LO-FI', 'Modern Radio, Vintage Radio, Phone Line 1, Phone Line 2.')],
)

# ================================================================ RM90X
PROGS = ("1–4 REV 1 HALL, REV 2 ROOM, REV 3 VOCAL, REV 4 PLATE · 5–6 EARLY REF. 1 et 2 · 7 DELAY L-R · 8 STEREO ECHO · 9–10 STEREO FLANGE A et B · "
         "11–12 CHORUS A et B · 13 STEREO PHASING · 14 TREMOLO · 15 SYMPHONIC · 16 GATE REVERB · 17 REVERSE GATE · 18 ADR-NOISE GATE · "
         "19 COMPRESSOR · 20 REVERB & GATE · 21–24 PITCH CHANGE A à D · 25–26 FREEZE A et B · 27 PAN · 28 TRIGGERED PAN · 29 DELAY VIBRATO · "
         "30 PARAMETRIC EQ")
X90 = dict(name='RM90X', img='rm90x_face.png', version='1.7')
X90['FR'] = dict(
 sub="Multi-effet numérique inspiré de la Yamaha SPX90II",
 cap="La façade de RM90X (rendu par le code du plug-in, réglages par défaut ; dans REAPER, l'écran LCD affiche le programme et ses paramètres).",
 S=[
  ('1. Présentation', [
   "<b>RM90X</b> reprend la Yamaha SPX90II, le multi-effet des studios et des scènes de la fin des années 80 : ses <b>30 programmes d'usine</b> "
   "(réverbes, délais, modulations, pitch, freeze, gate, compresseur…), sa face avant et surtout son <b>grain</b> numérique.",
   "IMAGE",
   "<b>Conversion</b> : comme l'appareil, l'entrée est sommée en mono puis traitée à <b>31,25 kHz en 16 bits</b> quelle que soit la fréquence "
   "du projet, avec ses filtres d'entrée et de sortie (aigu coupé vers 12,5 kHz). Les réverbes ont été calées sur 46 réponses impulsionnelles "
   "de l'appareil. Aucune latence. Écrêtage permanent à 0 dBFS en sortie (convertisseur).",
  ]),
  ('2. Installation', inst('FR', 'RM90X', 'Reverb', "Les 30 programmes d'usine sont dans l'appareil ; les mémoires 31 à 90 accueillent vos "
                           "propres réglages, enregistrés avec le projet.")),
  ('3. Les programmes', [PROGS]),
  ('4. La face avant', [
   "BUL:<b>MEMORY ▼ ▲</b> : choisir une mémoire (le numéro clignote), puis <b>RECALL</b> pour la charger. Double-clic sur le numéro : saisie "
   "au clavier (1 à 90).",
   "BUL:<b>PARAMETER</b> : paramètre suivant du programme. <b>BALANCE</b> : réglage BALANCE puis OUT LVL.",
   "BUL:<b>DEC / INC</b> (ou glisser verticalement / molette sur l'écran LCD) : changer la valeur ; maintenu = répétition qui accélère. "
   "Maj = fin, Ctrl-clic = valeur d'usine.",
   "BUL:<b>STORE</b> : enregistrer dans une mémoire 31 à 90 (1 à 30 = usine, protégées).",
   "BUL:<b>UTILITY</b> : EDIT TITLE (nom de la mémoire au clavier), MIDI CH, PGM CHANGE.",
   "BUL:<b>TRIGGER</b> : la pédale de l'appareil (déclenchement des programmes à déclenchement, freeze manuel). <b>BYPASS</b> : contournement.",
   "BUL:<b>INPUT</b> (potard et LED de niveau) : niveau d'entrée ; <b>WET/DRY</b> : mélange global après OUT LVL (100 % = traité seul).",
  ]),
  ('5. Options', [
   "BUL:<b>CHARACTER</b> : <b>MODERN</b> = le son direct reste propre (hors convertisseur) ; <b>VINTAGE</b> = le direct passe aussi par le "
   "convertisseur 31,25 kHz / 16 bits, comme sur l'appareil.",
   "BUL:<b>DRY</b> (en MODERN) : son direct en stéréo ou en mono.",
  ]),
  ('6. Bien démarrer', [
   "BUL:<b>En envoi (bus d'effet)</b> : WET/DRY 100 %, puis envoyez les pistes vers ce bus. C'est l'usage classique d'une SPX.",
   "BUL:<b>En insert</b> : WET/DRY ou BALANCE pour doser l'effet.",
   "BUL:<b>Caisse claire années 80</b> : GATE REVERB ou REVERSE GATE. <b>Doublage de voix</b> : PITCH CHANGE avec quelques cents d'écart.",
  ]),
 ],
)
X90['EN'] = dict(
 sub="Digital multi-effect inspired by the Yamaha SPX90II",
 cap="The RM90X panel (rendered from the plug-in code, default settings; in REAPER, the LCD shows the program and its parameters).",
 S=[
  ('1. Overview', [
   "<b>RM90X</b> recreates the Yamaha SPX90II, the multi-effect of late-1980s studios and stages: its <b>30 factory programs</b> (reverbs, "
   "delays, modulations, pitch, freeze, gate, compressor…), its front panel and above all its digital <b>grain</b>.",
   "IMAGE",
   "<b>Conversion</b>: like the unit, the input is summed to mono then processed at <b>31.25 kHz, 16 bits</b> whatever the project rate, with "
   "its input and output filters (highs cut around 12.5 kHz). The reverbs were matched to 46 impulse responses of the unit. No latency. "
   "Permanent clipping at 0 dBFS at the output (converter).",
  ]),
  ('2. Installation', inst('EN', 'RM90X', 'Reverb', "The 30 factory programs are built in; memories 31 to 90 hold your own settings, saved "
                           "with the project.")),
  ('3. Programs', [PROGS.replace(' et ', ' and ').replace(' à ', ' to ')]),
  ('4. Front panel', [
   "BUL:<b>MEMORY ▼ ▲</b>: choose a memory (the number blinks), then <b>RECALL</b> to load it. Double-click the number: keyboard entry (1 to 90).",
   "BUL:<b>PARAMETER</b>: next parameter of the program. <b>BALANCE</b>: BALANCE then OUT LVL.",
   "BUL:<b>DEC / INC</b> (or drag vertically / wheel on the LCD): change the value; held = repeat that speeds up. Shift = fine, Ctrl-click = "
   "factory value.",
   "BUL:<b>STORE</b>: save to a memory 31 to 90 (1 to 30 = factory, protected).",
   "BUL:<b>UTILITY</b>: EDIT TITLE (memory name by keyboard), MIDI CH, PGM CHANGE.",
   "BUL:<b>TRIGGER</b>: the unit's footswitch (triggering programs, manual freeze). <b>BYPASS</b>: bypass.",
   "BUL:<b>INPUT</b> (knob and level LEDs): input level; <b>WET/DRY</b>: global blend after OUT LVL (100 % = processed only).",
  ]),
  ('5. Options', [
   "BUL:<b>CHARACTER</b>: <b>MODERN</b> = the direct sound stays clean (outside the converter); <b>VINTAGE</b> = the direct sound also goes "
   "through the 31.25 kHz / 16-bit converter, like the unit.",
   "BUL:<b>DRY</b> (in MODERN): direct sound in stereo or mono.",
  ]),
  ('6. Getting started', [
   "BUL:<b>As a send (effect bus)</b>: WET/DRY 100 %, then send tracks to that bus. The classic way to use an SPX.",
   "BUL:<b>As an insert</b>: WET/DRY or BALANCE to dose the effect.",
   "BUL:<b>1980s snare</b>: GATE REVERB or REVERSE GATE. <b>Vocal doubling</b>: PITCH CHANGE with a few cents of detune.",
  ]),
 ],
)

for n in ('RM1982chorus', 'RM1982flanger', 'RM1982phaser', 'RM1982Delay'):
    KB[n] = (ALL, ALL_EN)
KB['RM90X'] = ("Double-clic sur le numéro de mémoire pour le taper ; sur l'écran LCD, glisser ou molette = valeur.",
               "Double-click the memory number to type it; on the LCD, drag or wheel = value.")
TM.update({
 'RM1982chorus': ('', ''), 'RM1982flanger': ('', ''), 'RM1982phaser': ('', ''), 'RM1982Delay': ('', ''),
 'RMfreqshifter': ("Kilohearts est une marque de Kilohearts AB (le plug-in s'inspire de leur Frequency Shifter).",
                   "Kilohearts is a trademark of Kilohearts AB (the plug-in is inspired by their Frequency Shifter)."),
 'RM90X': ("Yamaha et SPX90 sont des marques de Yamaha Corporation.", "Yamaha and SPX90 are trademarks of Yamaha Corporation."),
})

if __name__ == '__main__':
    for P in (CH, FL, PH, FS, DLY, X90):
        for lang in ('FR', 'EN'): print(build(P, lang))
