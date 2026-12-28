# Manuels RMGbuss, RMMultidyn, RMdeRes, RMsidekicker, RMstabilizer, RMtrancegate (FR / EN)
# python3 make_manual_dyn5.py (dans plugins/) ; mise en page et textes communs de make_manual_dyn.py
from make_manual_dyn import install_fr, install_en, KB, TM, build
from make_manual_dyn2 import presets_fr, presets_en
from make_manual_dyn3 import SC_FR, SC_EN, NOPRE_FR, NOPRE_EN
from make_manual_dyn4 import cal

# ================================================================ RMGbuss
PGB = "<b>Modern Buss</b>, <b>Classic Buss</b>, <b>Drums Buss</b>, <b>PheryPeri</b>, <b>Vintage Buss</b>"
GB = dict(name='RMGbuss', img='rmgbuss_face.png', version='1.7')
GB['FR'] = dict(
 sub="Compresseur de bus VCA inspiré du compresseur de bus SSL série G",
 cap="La façade de RMGbuss (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RMGbuss</b> s'inspire du compresseur de bus de la console SSL série G, célèbre pour « coller » un mix ou un bus de batterie. "
   "Quelques réglages à crans, une VCA propre et une détection qui suit le signal déjà compressé : le mix reste cohérent et gagne en énergie.",
   "IMAGE",
   "<b>Fonctionnement</b> : le détecteur voit le signal compressé (comportement en contre-réaction), détecte les crêtes et les deux canaux "
   "sont toujours liés (le plus fort commande). Le genou dépend du ratio : 4 dB en 2:1, 0,8 dB en 4:1, 0,4 dB en 10:1. En <b>Auto</b>, le "
   "relâchement combine un temps rapide (100 ms) et un temps lent (12 s) : les crêtes relâchent vite, une compression soutenue lentement.",
   "<b>Chaîne du signal</b> : entrée → CALIB → transfo d'entrée (ANALOG) → VCA (détection avec SC FILTER) → MAKE-UP → MIX avec le sec → MODERN → "
   "compensation du CALIB → écrêteur 0 dBFS. Latence : zéro.",
  ]),
  ('2. Installation', install_fr('RMGbuss') + [presets_fr(PGB)]),
  ('3. Calibration', cal('FR', 'RMGbuss', "Repère : <b>THRESHOLD à 0</b> et ratio <b>10:1</b>, une sinusoïde à 0 VU (−18 dBFS RMS) est au seuil. "
                         "Les ratios plus bas abaissent le seuil effectif (−2 dB en 4:1, −4 dB en 2:1), comme sur l'appareil.")),
  ('4. Réglages', ['TABLE']),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "<b>1.</b> Ratio 2:1 ou 4:1, ATTACK 10 ou 30 ms, RELEASE Auto. <b>2.</b> Baissez <b>THRESHOLD</b> jusqu'à 2 à 4 dB sur le vumètre. "
   "<b>3.</b> Compensez avec <b>MAKE-UP</b> et comparez avec IN éteint.",
   "BUL:<b>Bus de mix</b> : 2:1 ou 4:1, ATTACK 30 ms, Auto, SC FILTER 60 à 100 Hz, 1 à 3 dB.",
   "BUL:<b>Bus batterie</b> : 4:1 ou 10:1, ATTACK 10 ms, RELEASE 0,1 ou 0,3 s, 4 à 8 dB, MIX 50 à 70 % pour garder l'attaque.",
   "BUL:<b>Son plus moderne</b> : MODERN retire un peu de bas-médium (−2 dB à 400 Hz) avec +1 dB de compensation.",
  ]),
  ('7. Questions fréquentes', [
   "QA:Pourquoi pas de STEREO LINK ?|Comme sur l'original, les deux canaux sont toujours liés pour garder l'image stéréo.",
   "QA:MAKE-UP agit-il sur le signal sec ?|Non : avec MIX, le make-up ne s'applique qu'au signal compressé.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('THRESHOLD', '−15 à +15 dB (déf. 0)', 'Seuil de compression.'),
  ('ATTACK', '0,1 / 0,3 / 1 / 3 / 10 / 30 ms (déf. 10)', 'Temps d\'attaque à crans ; clic sur une graduation pour la choisir.'),
  ('RATIO', '2:1 / 4:1 / 10:1 (déf. 4:1)', 'Ratio à crans.'),
  ('RELEASE', '0,1 / 0,3 / 0,6 / 1,2 s, Auto (déf. Auto)', 'Relâchement à crans ; Auto = programme (voir § 1).'),
  ('MAKE-UP', '−5 à +15 dB (déf. 0)', 'Gain après compression.'),
  ('SC FILTER', 'OFF à 500 Hz', 'Coupe-bas 12 dB/oct sur la détection seulement.'),
  ('MIX', '0 à 100 % (déf. 100)', 'Compression parallèle.'),
  ('IN', 'on / off (déf. on)', 'Met le compresseur en service.'),
  ('ANALOG / MODERN', 'on / off', 'Saturation d\'entrée / EQ de sortie −2 dB à 400 Hz (+1 dB).'),
  ('CALIB', '−12 à +12 dB (déf. 0)', 'Trim d\'entrée compensé en sortie (§ 3).'),
 ],
)
GB['EN'] = dict(
 sub="VCA bus compressor inspired by the SSL G-series bus compressor",
 cap="The RMGbuss panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RMGbuss</b> is inspired by the SSL G-series console bus compressor, famous for \"gluing\" a mix or a drum bus. A few stepped controls, "
   "a clean VCA and detection that follows the already compressed signal: the mix stays coherent and gains energy.",
   "IMAGE",
   "<b>How it works</b>: the detector sees the compressed signal (feedback behaviour), detects peaks, and both channels are always linked (the "
   "louder one drives). The knee depends on the ratio: 4 dB at 2:1, 0.8 dB at 4:1, 0.4 dB at 10:1. In <b>Auto</b>, release combines a fast "
   "(100 ms) and a slow (12 s) time: peaks release fast, sustained compression slowly.",
   "<b>Signal flow</b>: input → CALIB → input transformer (ANALOG) → VCA (detection with SC FILTER) → MAKE-UP → MIX with the dry → MODERN → CALIB "
   "compensation → 0 dBFS clipper. Latency: zero.",
  ]),
  ('2. Installation', install_en('RMGbuss') + [presets_en(PGB)]),
  ('3. Calibration', cal('EN', 'RMGbuss', "Reference: <b>THRESHOLD at 0</b> and ratio <b>10:1</b>, a sine at 0 VU (−18 dBFS RMS) sits at the "
                         "threshold. Lower ratios lower the effective threshold (−2 dB at 4:1, −4 dB at 2:1), as on the unit.")),
  ('4. Controls', ['TABLE']),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "<b>1.</b> Ratio 2:1 or 4:1, ATTACK 10 or 30 ms, RELEASE Auto. <b>2.</b> Lower <b>THRESHOLD</b> to 2 to 4 dB on the meter. <b>3.</b> Make "
   "up with <b>MAKE-UP</b> and compare with IN off.",
   "BUL:<b>Mix bus</b>: 2:1 or 4:1, ATTACK 30 ms, Auto, SC FILTER 60 to 100 Hz, 1 to 3 dB.",
   "BUL:<b>Drum bus</b>: 4:1 or 10:1, ATTACK 10 ms, RELEASE 0.1 or 0.3 s, 4 to 8 dB, MIX 50 to 70 % to keep the attack.",
   "BUL:<b>More modern sound</b>: MODERN takes out a little low-mid (−2 dB at 400 Hz) with +1 dB of make-up.",
  ]),
  ('7. FAQ', [
   "QA:Why no STEREO LINK?|As on the original, both channels are always linked to keep the stereo image.",
   "QA:Does MAKE-UP affect the dry signal?|No: with MIX, make-up only applies to the compressed signal.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('THRESHOLD', '−15 to +15 dB (def. 0)', 'Compression threshold.'),
  ('ATTACK', '0.1 / 0.3 / 1 / 3 / 10 / 30 ms (def. 10)', 'Stepped attack; click a scale mark to pick it.'),
  ('RATIO', '2:1 / 4:1 / 10:1 (def. 4:1)', 'Stepped ratio.'),
  ('RELEASE', '0.1 / 0.3 / 0.6 / 1.2 s, Auto (def. Auto)', 'Stepped release; Auto = programme-dependent (see § 1).'),
  ('MAKE-UP', '−5 to +15 dB (def. 0)', 'Gain after compression.'),
  ('SC FILTER', 'OFF to 500 Hz', '12 dB/oct low cut on the detection only.'),
  ('MIX', '0 to 100 % (def. 100)', 'Parallel compression.'),
  ('IN', 'on / off (def. on)', 'Puts the compressor in.'),
  ('ANALOG / MODERN', 'on / off', 'Input saturation / output EQ −2 dB at 400 Hz (+1 dB).'),
  ('CALIB', '−12 to +12 dB (def. 0)', 'Input trim compensated at the output (§ 3).'),
 ],
)

# ================================================================ RMMultidyn
PMD = "<b>SC Kick to bass</b>, <b>Vocal Fixxer</b>, <b>Master</b>"
MD = dict(name='RMMultidyn', img='rmmultidyn_face.png', version='1.4')
MD['FR'] = dict(
 sub="Compresseur / expandeur multibande propre avec analyseur",
 cap="La façade de RMMultidyn (rendu par le code du plug-in, 3 bandes par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RMMultidyn</b> découpe le son en <b>1 à 6 bandes</b> et applique à chacune sa propre compression ou expansion, vers le bas ou vers le "
   "haut. On l'utilise pour tenir le grave d'une basse sans toucher l'aigu, adoucir une voix nasale seulement quand elle force, contrôler les "
   "aigus d'un master, ou baisser le grave d'une basse à chaque coup de grosse caisse (side-chain par bande).",
   "IMAGE",
   "Les crossovers vont de 6 à 48 dB/oct et leur somme est <b>parfaitement plate</b> : sans traitement, le son ressort intact. L'analyseur "
   "en fond est incliné de +3 dB/oct (un bruit rose apparaît plat). <b>Latence nulle</b>, pas d'écrêteur interne.",
  ]),
  ('2. Installation', install_fr('RMMultidyn') + [presets_fr(PMD)]),
  ('3. Travailler dans l\'écran', [
   "BUL:<b>Double-clic</b> dans une bande : la coupe en deux à cet endroit (jusqu'à 6 bandes). <b>DELETE</b> ou la touche Suppr : supprime la "
   "bande sélectionnée (fusion avec la voisine). <b>&lt; &gt;</b> : bande précédente / suivante.",
   "BUL:<b>Glisser une ligne de crossover</b> : change sa fréquence ; <b>molette</b> sur la ligne : change sa pente (affichée en haut).",
   "BUL:<b>Glisser le point</b> d'une bande : verticalement = RANGE, horizontalement = déplacer la bande. <b>Molette</b> sur une bande = THRESHOLD.",
   "BUL:<b>Alt-clic</b> = bypass de la bande ; <b>clic droit</b> = menu de la bande ; <b>Ctrl</b> (Cmd) maintenu = écoute en solo de la bande "
   "sous le pointeur ; glisser au clic droit dans le vide = sélection de plusieurs bandes.",
   "BUL:Maj (Shift) = réglage fin. Double-clic sur une valeur = saisie au clavier.",
  ]),
  ('4. Réglages d\'une bande', ['TABLE']),
  ('5. Barre du bas', [
   "BUL:<b>ANALYZER</b> : OFF, PEAK ou RMS (500 ms), et <b>PRE</b> pour analyser le signal avant traitement.",
   "BUL:<b>RANGE</b> : échelle de l'écran (6, 12, 24 ou 36 dB).",
   "BUL:<b>MIX</b> (0 à 100 %) et <b>OUTPUT</b> (−24 à +24 dB) s'appliquent à tout le plug-in.",
  ]),
  ('6. Bien démarrer', [
   "<b>1.</b> Partez d'un preset ou des 3 bandes par défaut. <b>2.</b> Placez les crossovers autour de la zone à traiter (Ctrl maintenu pour "
   "l'écouter). <b>3.</b> Dans cette bande, réglez THRESHOLD puis RANGE : −3 à −6 dB suffisent souvent.",
   "BUL:<b>Voix nasale</b> : une bande étroite vers 800 Hz à 1,5 kHz, COMP, RANGE −4 dB, attaque rapide.",
   "BUL:<b>Grave d'une basse</b> : bande sous 120 Hz, COMP, ratio 3:1, AUTO RELEASE.",
   "BUL:<b>Basse qui s'efface sous la grosse caisse</b> : grosse caisse en entrée 3/4, bande grave de la basse en SC Ext 3/4 (preset "
   "<b>SC Kick to bass</b>).",
   "BUL:<b>Aigus ternes</b> : bande haute en EXPAND avec RANGE positif (expansion vers le haut) pour faire ressortir les transitoires.",
  ]),
  ('7. Questions fréquentes', [
   "QA:Que veut dire un RANGE positif ?|Vers le haut : en COMP, les passages calmes remontent (compression vers le haut) ; en EXPAND, les "
   "passages forts remontent (expansion vers le haut). Un RANGE négatif agit vers le bas.",
   "QA:À quoi servent les sorties par bande ?|Chaque bande peut sortir sur une autre paire de canaux (3/4 à 11/12) pour la traiter sur une "
   "autre piste ; la somme reste parfaite.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('COMP / EXPAND', 'boutons', 'Compression ou expansion.'),
  ('THRESHOLD', '−80 à 0 dB (déf. −20)', 'Seuil de la bande.'),
  ('RANGE', '−30 à +30 dB (déf. −6)', 'Variation de gain maximale ; négatif = vers le bas, positif = vers le haut.'),
  ('RATIO', '1:1 à 100:1 (déf. 2:1)', 'Ratio.'),
  ('KNEE', '0 à 30 dB (déf. 6)', 'Genou.'),
  ('ATTACK / RELEASE', '0–50 ms / 50–3000 ms', 'Temps (déf. 10 ms / 150 ms) ; AUTO RELEASE selon le programme.'),
  ('OUTPUT', '−24 à +24 dB (déf. 0)', 'Gain de la bande.'),
  ('Canal', 'STEREO / DUAL L/R / LEFT / RIGHT / MID / SIDE', 'Quels canaux la bande traite.'),
  ('SC', 'INTERNAL / Ext 3/4 / Ext 5/6 / Band 1–6', 'Source de détection, filtrée par la bande.'),
  ('OUT', '1/2 à 11/12', 'Sortie de la bande.'),
  ('BYPASS / SOLO / MUTE', 'boutons', 'État de la bande.'),
 ],
)
MD['EN'] = dict(
 sub="Clean multiband compressor / expander with analyzer",
 cap="The RMMultidyn panel (rendered from the plug-in code, 3 bands by default, no signal).",
 S=[
  ('1. Overview', [
   "<b>RMMultidyn</b> splits the sound into <b>1 to 6 bands</b> and applies its own compression or expansion, downward or upward, to each. "
   "Use it to hold a bass's low end without touching the highs, soften a nasal voice only when it pushes, control a master's highs, or dip a "
   "bass's lows on every kick hit (per-band side-chain).",
   "IMAGE",
   "Crossovers range from 6 to 48 dB/oct and their sum is <b>perfectly flat</b>: with no processing, the sound comes out untouched. The "
   "background analyzer is tilted +3 dB/oct (pink noise looks flat). <b>Zero latency</b>, no internal clipper.",
  ]),
  ('2. Installation', install_en('RMMultidyn') + [presets_en(PMD)]),
  ('3. Working in the display', [
   "BUL:<b>Double-click</b> inside a band: splits it in two at that point (up to 6 bands). <b>DELETE</b> or the Delete key: removes the "
   "selected band (merged with its neighbour). <b>&lt; &gt;</b>: previous / next band.",
   "BUL:<b>Drag a crossover line</b>: changes its frequency; <b>mouse wheel</b> on the line: changes its slope (shown at the top).",
   "BUL:<b>Drag a band's dot</b>: vertically = RANGE, horizontally = move the band. <b>Wheel</b> over a band = THRESHOLD.",
   "BUL:<b>Alt-click</b> = band bypass; <b>right-click</b> = band menu; hold <b>Ctrl</b> (Cmd) = solo the band under the pointer; right-drag "
   "in an empty area = select several bands.",
   "BUL:Shift = fine adjustment. Double-click a value = keyboard entry.",
  ]),
  ('4. Band controls', ['TABLE']),
  ('5. Bottom bar', [
   "BUL:<b>ANALYZER</b>: OFF, PEAK or RMS (500 ms), and <b>PRE</b> to analyse the signal before processing.",
   "BUL:<b>RANGE</b>: display scale (6, 12, 24 or 36 dB).",
   "BUL:<b>MIX</b> (0 to 100 %) and <b>OUTPUT</b> (−24 to +24 dB) apply to the whole plug-in.",
  ]),
  ('6. Getting started', [
   "<b>1.</b> Start from a preset or the 3 default bands. <b>2.</b> Place the crossovers around the zone to treat (hold Ctrl to hear it). "
   "<b>3.</b> In that band, set THRESHOLD then RANGE: −3 to −6 dB is often enough.",
   "BUL:<b>Nasal voice</b>: a narrow band around 800 Hz to 1.5 kHz, COMP, RANGE −4 dB, fast attack.",
   "BUL:<b>Bass low end</b>: band below 120 Hz, COMP, ratio 3:1, AUTO RELEASE.",
   "BUL:<b>Bass ducking under the kick</b>: kick on inputs 3/4, bass low band on SC Ext 3/4 (<b>SC Kick to bass</b> preset).",
   "BUL:<b>Dull highs</b>: high band in EXPAND with a positive RANGE (upward expansion) to bring out transients.",
  ]),
  ('7. FAQ', [
   "QA:What does a positive RANGE mean?|Upward: in COMP, quiet passages come up (upward compression); in EXPAND, loud passages come up (upward "
   "expansion). A negative RANGE acts downward.",
   "QA:What are the per-band outputs for?|Each band can go out on another channel pair (3/4 to 11/12) to process it on another track; the "
   "sum stays perfect.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('COMP / EXPAND', 'buttons', 'Compression or expansion.'),
  ('THRESHOLD', '−80 to 0 dB (def. −20)', 'Band threshold.'),
  ('RANGE', '−30 to +30 dB (def. −6)', 'Maximum gain change; negative = downward, positive = upward.'),
  ('RATIO', '1:1 to 100:1 (def. 2:1)', 'Ratio.'),
  ('KNEE', '0 to 30 dB (def. 6)', 'Knee.'),
  ('ATTACK / RELEASE', '0–50 ms / 50–3000 ms', 'Timing (def. 10 ms / 150 ms); AUTO RELEASE is programme-dependent.'),
  ('OUTPUT', '−24 to +24 dB (def. 0)', 'Band gain.'),
  ('Channel', 'STEREO / DUAL L/R / LEFT / RIGHT / MID / SIDE', 'Which channels the band processes.'),
  ('SC', 'INTERNAL / Ext 3/4 / Ext 5/6 / Band 1–6', 'Detection source, filtered by the band.'),
  ('OUT', '1/2 to 11/12', 'Band output.'),
  ('BYPASS / SOLO / MUTE', 'buttons', 'Band state.'),
 ],
)

# ================================================================ RMdeRes
PDR = ("<b>De-harsh my cymbals</b>, <b>Tight Bass</b>, <b>Make my Kick Tight Again</b>, <b>DrumRoomMagic</b>, <b>Guitar Defizz</b>, "
       "<b>57 Reso Killer</b>, <b>Snare cleaner</b>")
DR = dict(name='RMdeRes', img='rmderes_face.png', version='1.2')
DR['FR'] = dict(
 sub="Suppresseur dynamique de résonances",
 cap="La façade de RMdeRes (rendu par le code du plug-in, couleur verte, réglages par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RMdeRes</b> repère en temps réel les <b>résonances</b> (pics de fréquence qui dépassent le reste du spectre) et les baisse seulement "
   "quand elles apparaissent. C'est comme une multitude d'EQ dynamiques automatiques : aigus durs d'une cymbale, résonance d'une caisse ou "
   "d'une pièce, « fizz » d'une guitare saturée, sifflement d'un micro dynamique.",
   "IMAGE",
   "<b>Principe</b> : le spectre est analysé par FFT et comparé à sa propre enveloppe lissée ; ce qui dépasse est réduit fréquence par "
   "fréquence. L'écran montre la courbe de sensibilité (bande LO-HI et cloche FOCUS) et la réduction en cours.",
   "<b>Latence</b> : égale à la taille de la FFT (environ 43 ms à 48 kHz, affichée sous DELTA), compensée automatiquement par REAPER. À éviter "
   "en enregistrement ou sur scène ; pour le live, voyez RMdeResLive (latence nulle). Pas d'écrêteur interne.",
  ]),
  ('2. Installation', install_fr('RMdeRes') + [presets_fr(PDR)]),
  ('3. Réglages', ['TABLE']),
  ('4. Bande de travail et FOCUS', [
   "BUL:<b>LO</b> et <b>HI</b> limitent la zone traitée (bords adoucis sur une demi-octave). Glissez les poignées en haut de l'écran ; clic "
   "ou molette sur la valeur de pente pour la changer (6 à 96 dB/oct).",
   "BUL:<b>FOCUS</b> (FREQ, GAIN, Q) est une cloche de sensibilité : +6 dB = deux fois plus d'action dans cette zone, −6 dB = moitié moins. "
   "Le nœud se déplace dans l'écran, la molette change Q.",
  ]),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "<b>1.</b> Partez d'un preset proche. <b>2.</b> Montez <b>DEPTH</b> jusqu'à ce que la dureté disparaisse. <b>3.</b> Allumez <b>DELTA</b> : "
   "on ne doit entendre que des sifflements ou des résonances, pas la musique. <b>4.</b> Limitez la zone avec LO / HI et FOCUS, puis "
   "éteignez DELTA.",
   "BUL:<b>Cymbales, overheads</b> : LO 3 kHz, DETAIL 10 à 14, SOFT, RELEASE 50 à 100 ms.",
   "BUL:<b>Room, caisse claire</b> : LO 150 Hz, HI 2 kHz, DETAIL élevé pour des coupes étroites.",
   "BUL:<b>Plus subtil</b> : baissez MIX ou DEPTH plutôt que de rétrécir la bande.",
  ]),
  ('7. Questions fréquentes', [
   "QA:Le son devient terne.|DEPTH trop haut ou DETAIL trop bas (coupes larges) : baissez DEPTH, montez DETAIL, gardez AUTO GAIN allumé.",
   "QA:Que fait AUTO GAIN ?|Il rend en douceur l'énergie retirée (sur 400 ms, au plus +12 dB), pour comparer à niveau égal.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('DEPTH', '0 à 20 (déf. 7)', 'Quantité de réduction ; 20 = tout l\'excès est retiré.'),
  ('DETAIL', '0 à 20 (déf. 10)', '0 = coupes larges et douces, 20 = coupes très étroites.'),
  ('MODE SOFT / HARD', 'boutons', 'SOFT : les petits excès sont presque ignorés ; HARD : réduction proportionnelle.'),
  ('STEREO', 'LINK / DUAL / M/S', 'Détection commune, gauche et droite séparées, ou milieu et côtés séparés.'),
  ('SIDECHAIN', 'IN / EXT 3/4', 'Détection sur le signal ou sur les entrées 3/4.'),
  ('ATTACK / RELEASE', '1–200 ms / 10–1000 ms', 'Lissage dans le temps (déf. 1 ms / 50 ms).'),
  ('FOCUS FREQ / GAIN / Q', '20 Hz–20 kHz / ±12 dB / 0,1–10', 'Cloche de sensibilité (déf. 4,6 kHz, +6 dB, 0,72).'),
  ('LO / HI', '20 Hz – 20 kHz', 'Bande de travail (déf. 220 Hz – 13,2 kHz), pentes 6 à 96 dB/oct.'),
  ('MIX / OUTPUT', '0–100 % / ±12 dB', 'Mélange sec / traité ; gain de sortie.'),
  ('AUTO GAIN', 'on / off (déf. on)', 'Compense l\'énergie retirée.'),
  ('DELTA', 'on / off', 'Écoute de ce qui est retiré.'),
 ],
)
DR['EN'] = dict(
 sub="Dynamic resonance suppressor",
 cap="The RMdeRes panel (rendered from the plug-in code, green colour, default settings, no signal).",
 S=[
  ('1. Overview', [
   "<b>RMdeRes</b> spots <b>resonances</b> in real time (frequency peaks sticking out of the rest of the spectrum) and lowers them only when "
   "they appear. It is like a crowd of automatic dynamic EQs: harsh cymbal highs, drum or room ring, the \"fizz\" of a distorted guitar, the "
   "whistle of a dynamic mic.",
   "IMAGE",
   "<b>How it works</b>: the spectrum is analysed by FFT and compared to its own smoothed envelope; whatever sticks out is reduced frequency "
   "by frequency. The display shows the sensitivity curve (LO-HI band and FOCUS bell) and the current reduction.",
   "<b>Latency</b>: equal to the FFT size (about 43 ms at 48 kHz, shown below DELTA), automatically compensated by REAPER. Avoid it for "
   "recording or live; for live use, see RMdeResLive (zero latency). No internal clipper.",
  ]),
  ('2. Installation', install_en('RMdeRes') + [presets_en(PDR)]),
  ('3. Controls', ['TABLE']),
  ('4. Working band and FOCUS', [
   "BUL:<b>LO</b> and <b>HI</b> limit the treated zone (edges softened over half an octave). Drag the handles at the top of the display; click "
   "or wheel on the slope value to change it (6 to 96 dB/oct).",
   "BUL:<b>FOCUS</b> (FREQ, GAIN, Q) is a sensitivity bell: +6 dB = twice the action in that zone, −6 dB = half. The node moves in the display, "
   "the wheel changes Q.",
  ]),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "<b>1.</b> Start from a close preset. <b>2.</b> Raise <b>DEPTH</b> until the harshness goes away. <b>3.</b> Turn on <b>DELTA</b>: you "
   "should only hear hiss or resonances, not the music. <b>4.</b> Limit the zone with LO / HI and FOCUS, then turn DELTA off.",
   "BUL:<b>Cymbals, overheads</b>: LO 3 kHz, DETAIL 10 to 14, SOFT, RELEASE 50 to 100 ms.",
   "BUL:<b>Room, snare</b>: LO 150 Hz, HI 2 kHz, high DETAIL for narrow cuts.",
   "BUL:<b>More subtle</b>: lower MIX or DEPTH rather than narrowing the band.",
  ]),
  ('7. FAQ', [
   "QA:The sound gets dull.|DEPTH too high or DETAIL too low (wide cuts): lower DEPTH, raise DETAIL, keep AUTO GAIN on.",
   "QA:What does AUTO GAIN do?|It gently gives back the removed energy (over 400 ms, at most +12 dB), to compare at equal level.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('DEPTH', '0 to 20 (def. 7)', 'Amount of reduction; 20 = the whole excess is removed.'),
  ('DETAIL', '0 to 20 (def. 10)', '0 = wide, soft cuts, 20 = very narrow cuts.'),
  ('MODE SOFT / HARD', 'buttons', 'SOFT: small excesses are mostly ignored; HARD: proportional reduction.'),
  ('STEREO', 'LINK / DUAL / M/S', 'Common detection, separate left and right, or separate mid and sides.'),
  ('SIDECHAIN', 'IN / EXT 3/4', 'Detection on the signal or on inputs 3/4.'),
  ('ATTACK / RELEASE', '1–200 ms / 10–1000 ms', 'Smoothing over time (def. 1 ms / 50 ms).'),
  ('FOCUS FREQ / GAIN / Q', '20 Hz–20 kHz / ±12 dB / 0.1–10', 'Sensitivity bell (def. 4.6 kHz, +6 dB, 0.72).'),
  ('LO / HI', '20 Hz – 20 kHz', 'Working band (def. 220 Hz – 13.2 kHz), slopes 6 to 96 dB/oct.'),
  ('MIX / OUTPUT', '0–100 % / ±12 dB', 'Dry / processed blend; output gain.'),
  ('AUTO GAIN', 'on / off (def. on)', 'Makes up for the removed energy.'),
  ('DELTA', 'on / off', 'Listen to what is removed.'),
 ],
)

# ================================================================ RMsidekicker
SK = dict(name='RMsidekicker', img='rmsidekicker_face.png', version='1.4')
SK['FR'] = dict(
 sub="Modeleur d'effet side-chain (ducking / pumping)",
 cap="La façade de RMsidekicker (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RMsidekicker</b> crée l'effet « side-chain » des musiques électroniques sans compresseur : une courbe qui baisse puis remonte le son à "
   "chaque temps (ducking), ou l'inverse (pumping). Il ne joue pas seulement sur le volume : la même courbe peut piloter l'équilibre M/S, "
   "un filtre, un plateau d'EQ ou une réduction de résolution.",
   "IMAGE",
   "L'écran au centre dessine la courbe sur un cycle (de gauche à droite) ; la colonne de droite choisit la <b>cible</b>. <b>Latence nulle</b>.",
  ]),
  ('2. Installation', install_fr('RMsidekicker') + [NOPRE_FR]),
  ('3. Horloge et déclenchement', [
   "BUL:<b>CLOCK</b> : <b>SYNC</b> (durée du cycle en valeur de note, de 2/1 à 1/32, pointée ou en triolet ; clic sur la valeur pour la "
   "choisir) ou <b>FREE</b> (0,1 à 20 Hz).",
   "BUL:<b>TRIGGER</b> : <b>AUTO</b> (tourne seul, calé sur le tempo), <b>MIDI</b> (chaque note jouée relance un cycle) ou <b>AUDIO</b> (un "
   "coup qui dépasse THRESHOLD relance le cycle ; la source est l'entrée 3/4 ou le signal principal).",
   "BUL:<b>OFFSET</b> laisse passer le début du son avant que la courbe commence (en % du cycle) : l'attaque de la note reste intacte.",
  ]),
  ('4. Courbes et cibles', ['TABLE']),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "<b>1.</b> SYNC 1/4, TRIGGER AUTO, courbe SOFT, cible M/S GAIN, AMOUNT 100 % : le pumping classique sur une nappe ou une basse. "
   "<b>2.</b> Réglez VARIANT pour la vitesse de remontée. <b>3.</b> Dosez avec AMOUNT.",
   "BUL:<b>Suivre la vraie grosse caisse</b> : TRIGGER AUDIO, grosse caisse envoyée sur les entrées 3/4, THRESHOLD juste sous les coups.",
   "BUL:<b>Effet de filtre rythmique</b> : cible LOW-PASS, TWEAK pour la résonance, courbe WAVE.",
   "BUL:<b>Montée vers le temps</b> : courbe WAVE (le son gonfle vers le temps suivant), ou FLIP pour inverser n'importe quelle courbe.",
  ]),
  ('7. Questions fréquentes', [
   "QA:Le volume baisse quand j'insère le plug-in.|C'est la courbe : baissez AMOUNT, ou passez en BYPASS (en haut à droite) pour comparer. "
   "IN TRIM et OUT TRIM, avec leurs mètres, règlent les niveaux d'entrée et de sortie.",
   "QA:Le mode MIDI ne fait rien.|La piste doit recevoir des notes MIDI (élément MIDI ou envoi MIDI vers la piste) : chaque note-on lance un cycle.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('SOFT / HARD / WAVE', 'boutons', 'SOFT : comme un compresseur (VARIANT = relâchement). HARD : coupure franche (VARIANT = point de bascule). WAVE : montée vers le temps, sinus, double sinus (VARIANT).'),
  ('FLIP', 'on / off', 'Inverse la courbe : le ducking devient pumping.'),
  ('VARIANT', '0 à 100 (déf. 50)', 'Forme de la courbe, selon le type choisi.'),
  ('AMOUNT', '0 à 100 % (déf. 100)', 'Intensité de l\'effet.'),
  ('TARGET', '8 cibles', 'M/S GAIN (TWEAK = équilibre milieu / côtés), HI SHELF et LO SHELF (TWEAK = fréquence), DECIMATE (TWEAK = lissage), HIGH-PASS, LOW-PASS, BAND-PASS, NOTCH (TWEAK = résonance).'),
  ('TWEAK', '0 à 100 (déf. 50)', 'Réglage propre à la cible (sous la liste).'),
  ('THRESHOLD / OFFSET', '−60 à 0 dB / 0 à 100 %', 'Seuil du déclenchement AUDIO (déf. −24 dB) ; décalage du départ de la courbe.'),
  ('IN TRIM / OUT TRIM', '−24 à +24 dB', 'Niveaux d\'entrée et de sortie.'),
  ('ACTIVE / BYPASS', 'bouton', 'Contournement.'),
 ],
)
SK['EN'] = dict(
 sub="Sidechain-style ducking / pumping shaper",
 cap="The RMsidekicker panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RMsidekicker</b> creates the \"side-chain\" effect of electronic music without a compressor: a curve that drops then raises the sound on "
   "each beat (ducking), or the reverse (pumping). It does not only work on volume: the same curve can drive the M/S balance, a filter, an EQ "
   "shelf or a resolution reduction.",
   "IMAGE",
   "The centre display draws the curve over one cycle (left to right); the right column picks the <b>target</b>. <b>Zero latency</b>.",
  ]),
  ('2. Installation', install_en('RMsidekicker') + [NOPRE_EN]),
  ('3. Clock and trigger', [
   "BUL:<b>CLOCK</b>: <b>SYNC</b> (cycle length as a note value, from 2/1 to 1/32, dotted or triplet; click the value to pick it) or <b>FREE</b> "
   "(0.1 to 20 Hz).",
   "BUL:<b>TRIGGER</b>: <b>AUTO</b> (runs on its own, locked to the tempo), <b>MIDI</b> (each played note restarts a cycle) or <b>AUDIO</b> (a hit "
   "above THRESHOLD restarts the cycle; the source is input 3/4 or the main signal).",
   "BUL:<b>OFFSET</b> lets the start of the sound through before the curve begins (as % of the cycle): the note's attack stays intact.",
  ]),
  ('4. Curves and targets', ['TABLE']),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "<b>1.</b> SYNC 1/4, TRIGGER AUTO, SOFT curve, M/S GAIN target, AMOUNT 100 %: classic pumping on a pad or bass. <b>2.</b> Set VARIANT for "
   "the recovery speed. <b>3.</b> Dose with AMOUNT.",
   "BUL:<b>Follow the real kick</b>: TRIGGER AUDIO, kick sent to inputs 3/4, THRESHOLD just below the hits.",
   "BUL:<b>Rhythmic filter effect</b>: LOW-PASS target, TWEAK for resonance, WAVE curve.",
   "BUL:<b>Swell into the beat</b>: WAVE curve (the sound swells towards the next beat), or FLIP to invert any curve.",
  ]),
  ('7. FAQ', [
   "QA:The volume drops when I insert the plug-in.|That is the curve: lower AMOUNT, or switch to BYPASS (top right) to compare. IN TRIM and "
   "OUT TRIM, with their meters, set the input and output levels.",
   "QA:MIDI mode does nothing.|The track must receive MIDI notes (a MIDI item or a MIDI send to the track): each note-on starts a cycle.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('SOFT / HARD / WAVE', 'buttons', 'SOFT: compressor-like (VARIANT = release). HARD: hard switch (VARIANT = switch point). WAVE: swell into the beat, sine, double sine (VARIANT).'),
  ('FLIP', 'on / off', 'Inverts the curve: ducking becomes pumping.'),
  ('VARIANT', '0 to 100 (def. 50)', 'Curve shape, depending on the chosen type.'),
  ('AMOUNT', '0 to 100 % (def. 100)', 'Effect intensity.'),
  ('TARGET', '8 targets', 'M/S GAIN (TWEAK = mid / side balance), HI SHELF and LO SHELF (TWEAK = frequency), DECIMATE (TWEAK = smoothing), HIGH-PASS, LOW-PASS, BAND-PASS, NOTCH (TWEAK = resonance).'),
  ('TWEAK', '0 to 100 (def. 50)', 'Target-specific setting (below the list).'),
  ('THRESHOLD / OFFSET', '−60 to 0 dB / 0 to 100 %', 'AUDIO trigger threshold (def. −24 dB); curve start offset.'),
  ('IN TRIM / OUT TRIM', '−24 to +24 dB', 'Input and output levels.'),
  ('ACTIVE / BYPASS', 'button', 'Bypass.'),
 ],
)

# ================================================================ RMstabilizer
ST = dict(name='RMstabilizer', img='rmstabilizer_face.png', version='1.1')
ST['FR'] = dict(
 sub="Ajusteur automatique de volume (rider) sur la sonie momentanée",
 cap="La façade de RMstabilizer (rendu par le code du plug-in, couleur verte, réglages par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RMstabilizer</b> fait le travail d'un ingénieur qui pousse et tire le fader en continu : il garde la <b>sonie momentanée</b> (LUFS, "
   "fenêtre de 400 ms, pondération K des normes ITU-R BS.1770 / EBU R128) aussi près que possible d'une cible. Une voix parlée ou chantée "
   "garde un niveau régulier sans compression ni pompage, et la compression qui suit travaille de façon plus constante.",
   "IMAGE",
   "L'écran trace la sonie d'entrée et de sortie et la cible (pointillés). À droite, le <b>fader</b> montre le gain appliqué en direct ; "
   "en bas, la sonie d'entrée, de sortie et le gain. Pas d'écrêteur.",
  ]),
  ('2. Installation', install_fr('RMstabilizer') + [NOPRE_FR]),
  ('3. Réglages', ['TABLE']),
  ('4. La porte d\'analyse', [
   "THRESHOLD filtre seulement ce que <b>l'analyse</b> écoute : il ne coupe jamais le son. Sous le seuil (silences, respirations, repisse), "
   "le gain n'est pas appliqué (0 dB), le fader devient gris (OFF) et revient très lentement vers 0 dB ; le rider garde sa dernière valeur "
   "pour la phrase suivante.",
   "Allumez <b>LISTEN</b> pour entendre ce que la porte laisse passer pendant le réglage, puis éteignez-le.",
   "Le fader revient à 0 dB à chaque départ de la lecture ou de l'enregistrement ; <b>RESET</b> (sous le fader), un double-clic ou un "
   "Ctrl-clic sur le fader le fait à la main.",
  ]),
  ('5. LOOK-AHEAD', [
   "Le sélecteur <b>OFF / LIGHT / FULL</b> règle l'anticipation. La latence ajoutée est compensée par REAPER.",
   "BUL:<b>OFF</b> (par défaut) : latence nulle, pour le direct.",
   "BUL:<b>LIGHT</b> : 512 échantillons d'avance (environ 10,7 ms à 48 kHz), pour les <b>grosses crêtes</b>. Le rider LUFS travaille comme en "
   "OFF, mais juste avant une crête qui sortirait à plus de 12 dB au-dessus de la cible, il baisse son gain (jamais sous −RANGE) et ne peut "
   "pas remonter pendant la crête et 50 ms après. Utile quand une attaque forte arrive alors que le rider pousse le gain.",
   "BUL:<b>FULL</b> : la sonie est mesurée 400 ms à l'avance, donc le gain bouge avant le changement de niveau. 400 ms de latence, "
   "réservé au mixage.",
  ]),
  ('6. Souris et clavier', None),
  ('7. Bien démarrer', [
   "<b>1.</b> Insérez RMstabilizer en premier sur la piste. <b>2.</b> Réglez <b>TARGET</b> sur le niveau moyen voulu (−23 LUFS par défaut). "
   "<b>3.</b> Montez THRESHOLD avec LISTEN allumé jusqu'à ne plus entendre que la voix, puis éteignez LISTEN. <b>4.</b> Ajustez RANGE et SPEED.",
   "BUL:<b>Voix parlée, podcast</b> : RANGE 6 à 9 dB, SPEED 400 à 800 ms.",
   "BUL:<b>Voix chantée</b> : RANGE 3 à 6 dB, SPEED 600 à 1200 ms pour garder les nuances.",
   "BUL:<b>Direct</b> : LOOK-AHEAD sur OFF, ou sur LIGHT si les attaques fortes ressortent trop.",
   "BUL:<b>Mixage</b> : LOOK-AHEAD sur FULL pour que le gain bouge avant le changement de niveau.",
  ]),
  ('8. Questions fréquentes', [
   "QA:Peut-on l'utiliser en direct ?|Oui : OFF n'a aucune latence et LIGHT ajoute seulement 512 échantillons. FULL ajoute 400 ms de "
   "latence (compensée par REAPER), réservé au mixage.",
   "QA:Est-ce un compresseur ?|Non : il ajuste lentement le niveau moyen. Même en LIGHT, il retient seulement son propre gain avant les "
   "grosses crêtes, il ne les écrase pas. Gardez un compresseur après lui si besoin.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('TARGET', '−36 à −6 LUFS (déf. −23)', 'Sonie momentanée à atteindre.'),
  ('RANGE', '1 à 24 dB (déf. ±4,5)', 'Correction maximale, vers le haut ou vers le bas.'),
  ('SPEED', '100 à 3000 ms (déf. 600)', 'Vitesse de suivi (temps de montée ; le gain descend deux fois plus vite).'),
  ('THRESHOLD', '−80 à −10 dBFS (déf. −50)', 'Seuil de la porte d\'analyse (§ 4).'),
  ('LISTEN', 'on / off', 'Écoute du signal filtré par la porte.'),
  ('LOOK-AHEAD', 'OFF / LIGHT / FULL (déf. OFF)', 'Anticipation : LIGHT = crêtes, 512 échantillons ; FULL = sonie, 400 ms (§ 5).'),
  ('RESET', 'bouton', 'Remet le fader à 0 dB.'),
 ],
)
ST['EN'] = dict(
 sub="Momentary loudness gain rider",
 cap="The RMstabilizer panel (rendered from the plug-in code, green colour, default settings, no signal).",
 S=[
  ('1. Overview', [
   "<b>RMstabilizer</b> does the job of an engineer constantly riding the fader: it keeps the <b>momentary loudness</b> (LUFS, 400 ms window, "
   "K-weighting from ITU-R BS.1770 / EBU R128) as close as possible to a target. A spoken or sung voice keeps an even level without "
   "compression or pumping, and the compressor after it works more consistently.",
   "IMAGE",
   "The display plots input and output loudness and the target (dashed). On the right, the <b>fader</b> shows the gain being applied live; at "
   "the bottom, input loudness, output loudness and gain. No clipper.",
  ]),
  ('2. Installation', install_en('RMstabilizer') + [NOPRE_EN]),
  ('3. Controls', ['TABLE']),
  ('4. The analysis gate', [
   "THRESHOLD only filters what the <b>analysis</b> listens to: it never mutes the sound. Below the threshold (silences, breaths, bleed), the "
   "gain is not applied (0 dB), the fader turns grey (OFF) and drifts very slowly back to 0 dB; the rider keeps its last value for the next phrase.",
   "Turn on <b>LISTEN</b> to hear what the gate lets through while setting it, then turn it off.",
   "The fader goes back to 0 dB at each start of playback or recording; <b>RESET</b> (below the fader), a double-click or a Ctrl-click on the "
   "fader does it by hand.",
  ]),
  ('5. LOOK-AHEAD', [
   "The <b>OFF / LIGHT / FULL</b> selector sets the anticipation. The added latency is compensated by REAPER.",
   "BUL:<b>OFF</b> (default): zero latency, for live use.",
   "BUL:<b>LIGHT</b>: 512 samples ahead (about 10.7 ms at 48 kHz), for <b>big peaks</b>. The loudness rider works as in OFF, but just "
   "before a peak that would come out more than 12 dB above the target, it pulls its gain down (never below −RANGE) and cannot rise during "
   "the peak and for 50 ms after. Useful when a loud attack arrives while the rider is boosting.",
   "BUL:<b>FULL</b>: the loudness is measured 400 ms ahead, so the gain moves before the level changes. 400 ms of latency, for mixing only.",
  ]),
  ('6. Mouse and keyboard', None),
  ('7. Getting started', [
   "<b>1.</b> Insert RMstabilizer first on the track. <b>2.</b> Set <b>TARGET</b> to the average level you want (−23 LUFS by default). "
   "<b>3.</b> Raise THRESHOLD with LISTEN on until you only hear the voice, then turn LISTEN off. <b>4.</b> Adjust RANGE and SPEED.",
   "BUL:<b>Speech, podcast</b>: RANGE 6 to 9 dB, SPEED 400 to 800 ms.",
   "BUL:<b>Sung vocals</b>: RANGE 3 to 6 dB, SPEED 600 to 1200 ms to keep the nuances.",
   "BUL:<b>Live</b>: LOOK-AHEAD on OFF, or on LIGHT if loud attacks stick out.",
   "BUL:<b>Mixing</b>: LOOK-AHEAD on FULL so the gain moves before the level changes.",
  ]),
  ('8. FAQ', [
   "QA:Can I use it live?|Yes: OFF has no latency and LIGHT only adds 512 samples. FULL adds 400 ms of latency (compensated by REAPER), "
   "for mixing only.",
   "QA:Is it a compressor?|No: it slowly adjusts the average level. Even in LIGHT, it only holds back its own gain before big peaks, it "
   "does not squash them. Keep a compressor after it if needed.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('TARGET', '−36 to −6 LUFS (def. −23)', 'Momentary loudness to reach.'),
  ('RANGE', '1 to 24 dB (def. ±4.5)', 'Maximum correction, up or down.'),
  ('SPEED', '100 to 3000 ms (def. 600)', 'How fast the gain follows (rise time; the gain goes down twice as fast).'),
  ('THRESHOLD', '−80 to −10 dBFS (def. −50)', 'Analysis gate threshold (§ 4).'),
  ('LISTEN', 'on / off', 'Hear the gated signal.'),
  ('LOOK-AHEAD', 'OFF / LIGHT / FULL (def. OFF)', 'Anticipation: LIGHT = peaks, 512 samples; FULL = loudness, 400 ms (§ 5).'),
  ('RESET', 'button', 'Puts the fader back to 0 dB.'),
 ],
)

# ================================================================ RMtrancegate
TG = dict(name='RMtrancegate', img='rmtrancegate_face.png', version='1.4')
TG['FR'] = dict(
 sub="Porte rythmique programmable (trance gate)",
 cap="La façade de RMtrancegate (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RMtrancegate</b> découpe le son en rythme, synchronisé sur le tempo du projet : chaque pas allumé laisse passer le son, chaque pas "
   "éteint le coupe. L'effet classique des nappes « hachées » de la trance et de l'électro, aussi utile pour donner du rythme à une guitare, "
   "une voix ou un pad.",
   "IMAGE",
   "Le motif se dessine sur une ligne de pas, de gauche à droite : <b>8 motifs</b> (boutons 1 à 8), de 1 à 32 pas chacun (STEPS, à gauche). Une enveloppe ADSR "
   "s'applique à chaque ouverture. <b>Latence nulle</b>.",
   "Depuis la version 1.4, la façade est <b>horizontale</b> pour tenir dans le docker du bas de REAPER : ouvrez la chaîne d'effets, clic droit sur "
   "la barre de titre, puis <b>Dock FX window in Docker</b>. Les motifs enregistrés dans vos projets sont conservés.",
  ]),
  ('2. Installation', install_fr('RMtrancegate') + [NOPRE_FR]),
  ('3. Dessiner un motif', [
   "BUL:<b>Clic</b> sur un pas : l'allume ou l'éteint.",
   "BUL:<b>Cliquer-glisser</b> : relie plusieurs pas en une seule ouverture longue (pas de nouvelle attaque entre eux). "
   "En glissant au-delà du dernier pas, la liaison continue sur le premier.",
   "BUL:<b>Clic droit</b> sur la ligne de pas : outils (effacer, remplir, inverser, décaler, renverser, aléatoire, copier / coller, motif d'usine).",
   "BUL:<b>STEPS</b> : les flèches changent le nombre de pas du motif (1 à 32) ; on peut aussi glisser le chiffre ou utiliser la molette dessus.",
   "BUL:Les notes MIDI <b>101 à 108</b> choisissent les motifs 1 à 8 pendant la lecture (tout le MIDI est transmis à la suite).",
  ]),
  ('4. Réglages', ['TABLE']),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "<b>1.</b> RESOLUTION 1/16. <b>2.</b> Cliquez les pas pour dessiner le rythme. <b>3.</b> Adoucissez avec ATTACK et "
   "RELEASE (quelques ms suppriment les clics). <b>4.</b> Baissez MIX pour un effet plus discret.",
   "BUL:<b>Haché net</b> : ATTACK 1 ms, DECAY court, SUSTAIN 100 %, RELEASE 5 à 15 ms.",
   "BUL:<b>Pulsé, plus doux</b> : ATTACK 10 à 30 ms, SUSTAIN 50 à 75 %, RELEASE 50 à 100 ms.",
   "BUL:<b>Changer de motif dans le morceau</b> : placez des notes 101 à 108 sur un élément MIDI de la piste.",
  ]),
  ('7. Questions fréquentes', [
   "QA:La porte tourne-t-elle à l'arrêt ?|Oui, au tempo du projet. Pendant la lecture, elle se cale sur la position du projet : le motif tombe toujours au même endroit de la mesure.",
   "QA:J'entends des clics.|Allongez un peu ATTACK et RELEASE.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('1 – 8', 'boutons', 'Choix du motif.'),
  ('RESOLUTION', '1/2 à 1/64 (déf. 1/16)', 'Durée d\'un pas (avec triolets 1/8T, 1/16T).'),
  ('ATTACK', '0 à 200 ms (déf. 1)', 'Ouverture de chaque pas.'),
  ('DECAY', '1 à 1000 ms (déf. 120)', 'Descente vers le niveau de SUSTAIN.'),
  ('SUSTAIN', '0 à 100 % (déf. 75)', 'Niveau tenu pendant le pas.'),
  ('RELEASE', '1 à 500 ms (déf. 15)', 'Fermeture à la fin du pas.'),
  ('MIX', '0 à 100 % (déf. 100)', 'Mélange sec / haché.'),
 ],
)
TG['EN'] = dict(
 sub="Programmable trance gate",
 cap="The RMtrancegate panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RMtrancegate</b> chops the sound rhythmically, locked to the project tempo: each lit step lets the sound through, each unlit step cuts "
   "it. The classic \"chopped\" pad effect of trance and electronic music, also great to add rhythm to a guitar, a voice or a pad.",
   "IMAGE",
   "The pattern is drawn on a line of steps, from left to right: <b>8 patterns</b> (buttons 1 to 8), 1 to 32 steps each (STEPS, on the left). An ADSR envelope applies "
   "to every opening. <b>Zero latency</b>.",
   "Since version 1.4 the panel is <b>horizontal</b> to fit REAPER's bottom docker: open the FX chain, right-click its title bar, then "
   "<b>Dock FX window in Docker</b>. Patterns saved in your projects are kept.",
  ]),
  ('2. Installation', install_en('RMtrancegate') + [NOPRE_EN]),
  ('3. Drawing a pattern', [
   "BUL:<b>Click</b> a step: turns it on or off.",
   "BUL:<b>Click and drag</b>: ties several steps into one long opening (no new attack between them). "
   "Drag past the last step and the tie carries on to the first one.",
   "BUL:<b>Right-click</b> the step line: tools (clear, fill, invert, shift, reverse, random, copy / paste, factory pattern).",
   "BUL:<b>STEPS</b>: the arrows change the pattern's number of steps (1 to 32); you can also drag the number or use the mouse wheel on it.",
   "BUL:MIDI notes <b>101 to 108</b> select patterns 1 to 8 during playback (all MIDI is passed through).",
  ]),
  ('4. Controls', ['TABLE']),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "<b>1.</b> RESOLUTION 1/16. <b>2.</b> Click the steps to draw the rhythm. <b>3.</b> Soften with ATTACK and RELEASE (a few "
   "ms remove clicks). <b>4.</b> Lower MIX for a subtler effect.",
   "BUL:<b>Hard chop</b>: ATTACK 1 ms, short DECAY, SUSTAIN 100 %, RELEASE 5 to 15 ms.",
   "BUL:<b>Softer pulse</b>: ATTACK 10 to 30 ms, SUSTAIN 50 to 75 %, RELEASE 50 to 100 ms.",
   "BUL:<b>Change pattern during the song</b>: put notes 101 to 108 in a MIDI item on the track.",
  ]),
  ('7. FAQ', [
   "QA:Does the gate run when stopped?|Yes, at the project tempo. During playback it locks to the project position: the pattern always lands at the same place in the bar.",
   "QA:I hear clicks.|Lengthen ATTACK and RELEASE a little.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('1 – 8', 'buttons', 'Pattern selection.'),
  ('RESOLUTION', '1/2 to 1/64 (def. 1/16)', 'Step length (with triplets 1/8T, 1/16T).'),
  ('ATTACK', '0 to 200 ms (def. 1)', 'Opening of each step.'),
  ('DECAY', '1 to 1000 ms (def. 120)', 'Fall to the SUSTAIN level.'),
  ('SUSTAIN', '0 to 100 % (def. 75)', 'Level held during the step.'),
  ('RELEASE', '1 to 500 ms (def. 15)', 'Closing at the end of the step.'),
  ('MIX', '0 to 100 % (def. 100)', 'Dry / chopped blend.'),
 ],
)

KB.update({
 'RMGbuss': ("Réglages saisissables : THRESHOLD, MAKE-UP, CALIB, SC FILTER (<b>off</b>), MIX. Les réglages à crans se choisissent en glissant "
             "ou d'un clic sur une graduation.",
             "Typable controls: THRESHOLD, MAKE-UP, CALIB, SC FILTER (<b>off</b>), MIX. Stepped controls are set by dragging or by clicking a scale mark."),
 'RMMultidyn': ("Double-clic sur une valeur de la bande ou de la barre du bas pour la taper (voir aussi § 3).",
                "Double-click a band value or a bottom-bar value to type it (see also § 3)."),
 'RMdeRes': ("Tous les potards sont saisissables, ainsi que LO et HI (clic sur la valeur dans l'écran) ; <b>4.6k</b> = 4600 Hz.",
             "Every knob is typable, as are LO and HI (click the value in the display); <b>4.6k</b> = 4600 Hz."),
 'RMsidekicker': ("Réglages saisissables : VARIANT, AMOUNT, TWEAK, IN TRIM, OUT TRIM, THRESHOLD, OFFSET.",
                  "Typable controls: VARIANT, AMOUNT, TWEAK, IN TRIM, OUT TRIM, THRESHOLD, OFFSET."),
 'RMstabilizer': ("Clic sur la valeur affichée sous un potard pour la taper. Double-clic ou Ctrl-clic sur le fader = RESET.",
                  "Click the value under a knob to type it. Double-click or Ctrl-click the fader = RESET."),
 'RMtrancegate': ("Réglages saisissables : ATTACK, DECAY, SUSTAIN, RELEASE, MIX. Clic sur RESOLUTION pour choisir la valeur.",
                  "Typable controls: ATTACK, DECAY, SUSTAIN, RELEASE, MIX. Click RESOLUTION to pick the value."),
})
TM.update({
 'RMGbuss': ("SSL est une marque de Solid State Logic.", "SSL is a trademark of Solid State Logic."),
 'RMMultidyn': ("FabFilter et Pro-MB sont des marques de FabFilter Software Instruments.", "FabFilter and Pro-MB are trademarks of FabFilter Software Instruments."),
 'RMdeRes': ("Soothe est une marque d'oeksound.", "Soothe is a trademark of oeksound."),
 'RMsidekicker': ('', ''), 'RMstabilizer': ('', ''),
 'RMtrancegate': ("Kilohearts est une marque de Kilohearts AB.", "Kilohearts is a trademark of Kilohearts AB."),
})

if __name__ == '__main__':
    for P in (GB, MD, DR, SK, ST, TG):
        for lang in ('FR', 'EN'): print(build(P, lang))
