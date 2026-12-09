# Manuels RM670, RM1176, RM1982clip (FR / EN) - réutilise la mise en page et les textes communs de make_manual_dyn.py
# python3 make_manual_dyn2.py (dans plugins/) -> RM670/, RM1176/, RM1982clip/
from make_manual_dyn import install_fr, install_en, CAL_FR, CAL_EN, KB, TM, build

def presets_fr(names):
    return "Presets d'usine (menu Presets de la fenêtre d'effet de REAPER) : %s. Vos propres réglages s'enregistrent avec le bouton <b>+</b>." % names
def presets_en(names):
    return "Factory presets (Presets menu of the REAPER FX window): %s. Save your own settings with the <b>+</b> button." % names

# ---------------------------------------------------------------- RM670
RM670 = dict(name='RM670', img='rm670_face.png', version='1.6')
RM670['FR'] = dict(
 sub="Limiteur stéréo à lampes variable-mu inspiré du Fairchild 670",
 cap="La façade de RM670 (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RM670</b> s'inspire du Fairchild 670, le limiteur stéréo à lampes des studios des années 50 et 60, devenu une référence de "
   "mastering et de bus. Deux voies complètes (gauche et droite, ou Mid et Side), chacune avec son gain d'entrée, son seuil, sa constante "
   "de temps et son vumètre. Le son est épais, doux, et la compression reste discrète même quand elle travaille.",
   "IMAGE",
   "Le principe est celui des <b>lampes variable-mu</b> : la tension de commande change la pente des lampes, donc leur gain. Le ratio "
   "<b>augmente avec la réduction</b> : presque 1:1 au début, jusqu'à environ 20:1 en limitation profonde, avec une courbe très progressive. "
   "Le side-chain est en contre-réaction (prélevé après l'étage de gain) et détecte les crêtes. La distorsion, surtout d'harmonique 3, "
   "monte doucement avec la réduction, comme sur l'appareil.",
   "<b>Chaîne du signal</b> : entrée → CALIB → (matriçage Mid/Side) → INPUT GAIN → étage variable-mu (ANALOG) → (retour en gauche / droite) "
   "→ OUT → filtres VINTAGE → compensation du CALIB → écrêteur 0 dBFS. Latence : zéro.",
  ]),
  ('2. Installation', install_fr('RM670') + [presets_fr("<b>Master Warmer</b> et <b>Oldies Buss</b>")]),
  ('3. Calibration', [p % 'RM670' if '%s' in p else p for p in CAL_FR] + [
   "Repère : <b>THRESHOLD à 10</b> et <b>DC à 5</b> donnent la courbe « usine » de l'appareil : la limitation commence vers +2 dBu "
   "(−20 dBFS RMS), puis la sortie ne monte plus que d'environ 2 dB quand l'entrée monte de 15 dB. <b>INPUT GAIN à 10</b> = gain unitaire.",
  ]),
  ('4. Réglages des deux voies', ['TABLE']),
  ('5. Constantes de temps', [
   "Le sélecteur <b>TIME CONSTANT</b> a six positions fixes, comme l'original. Les positions 5 et 6 ont un relâchement qui dépend du programme : "
   "rapide après une crête isolée, beaucoup plus lent quand les crêtes se répètent.",
   'TABLE3',
  ]),
  ('6. Réglages communs', ['TABLE4']),
  ('7. Souris et clavier', None),
  ('8. Bien démarrer', [
   "<b>1.</b> Laissez INPUT GAIN à 10 (+0 dB), TIME CONSTANT sur 3 et les vumètres sur <b>GR</b>. <b>2.</b> Réglez <b>THRESHOLD</b> jusqu'à "
   "voir 1 à 3 dB de réduction sur un bus, plus sur une source seule. <b>3.</b> Passez sur <b>OUT</b> et rattrapez le niveau avec "
   "<b>OUT</b> en bas de la façade.",
   "Points de départ (à ajuster à l'oreille) :",
   "BUL:<b>Bus de mix ou mastering</b> : LINK S.C. et LINK CTRL allumés, TIME CONSTANT 5 ou 6, 1 à 2 dB de réduction. Le relâchement auto "
   "garde le mix vivant.",
   "BUL:<b>Voix, basse</b> : TIME CONSTANT 2 ou 3, 3 à 6 dB.",
   "BUL:<b>Batterie, room</b> : TIME CONSTANT 1, beaucoup de réduction pour un son plus dense.",
   "BUL:<b>Mid/Side</b> : AGC sur MID/SIDE, puis plus de compression sur la voie Side (le haut) pour tenir l'espace ou sur la voie Mid "
   "pour tenir le centre (voix, basse, grosse caisse).",
   "BUL:<b>Couleur</b> : avec THRESHOLD à 0 il n'y a pas de limitation, le signal traverse seulement l'étage à lampes (avec ANALOG et VINTAGE "
   "pour plus de caractère).",
  ]),
  ('9. Questions fréquentes', [
   "QA:À quoi sert DC ?|C'est la polarisation de l'étage variable-mu. Vers 0, le point de limitation est plus net (limiteur dur) ; vers 10, "
   "la compression commence plus tôt et plus doucement. 5 est le réglage d'usine.",
   "QA:LINK S.C. ou LINK CTRL ?|LINK S.C. relie la <b>commande</b> des deux voies : elles compressent toujours de la même quantité, l'image "
   "stéréo ne bouge pas. LINK CTRL relie les <b>potards</b> : la voie du bas suit les réglages de la voie du haut. Sur un bus stéréo, "
   "allumez les deux.",
   "QA:Pourquoi le niveau change-t-il un peu avec VINTAGE ?|Les filtres retirent un peu de grave et d'aigu ; une compensation de +2 dB "
   "est appliquée pour garder un niveau perçu proche.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('INPUT GAIN', '0 – 20 (déf. 10)', 'Atténuateur à crans de 1 dB, gradué en dB d\'atténuation : 0 = +10 dB, 10 = gain unitaire, 20 = −10 dB. La valeur en dB s\'affiche dessous.'),
  ('THRESHOLD', '0 – 10 (déf. 8)', 'Gain du side-chain : chaque graduation donne environ 2,5 dB de limitation en plus. À 0, pas de limitation (simple étage à lampes).'),
  ('TIME CONSTANT', '1 – 6 (déf. 3)', 'Attaque et relâchement (voir § 5).'),
  ('METERING', 'IN / GR / OUT', 'Clic = position suivante : niveau d\'entrée, réduction de gain ou niveau de sortie sur le vumètre de la voie (0 VU = −18 dBFS).'),
 ],
 hd3=('Position', 'Attaque', 'Relâchement'),
 rows3=[('1', '0,2 ms', '0,3 s'), ('2', '0,2 ms', '0,8 s'), ('3', '0,4 ms', '2 s'), ('4', '0,8 ms', '5 s'),
        ('5', '0,4 ms', 'auto : 2 s après une crête isolée, jusqu\'à 10 s pour des crêtes répétées'),
        ('6', '0,2 ms', 'auto : 0,3 s après une crête isolée, 10 s pour des crêtes répétées, ~25 s pour un niveau soutenu')],
 hd4=('Réglage', 'Plage', 'Effet'),
 rows4=[
  ('AGC', 'LEFT-RIGHT / MID-SIDE', 'Deux limiteurs gauche et droite, ou matriçage Mid/Side : voie du haut = Mid (L+R)/2, voie du bas = Side (L−R)/2. Les titres des voies changent en conséquence.'),
  ('LINK S.C.', 'on / off', 'Une commande commune aux deux voies (même réduction de gain).'),
  ('LINK CTRL', 'on / off', 'La voie du bas reprend les réglages de la voie du haut.'),
  ('ANALOG', 'on / off', 'Légère saturation d\'entrée.'),
  ('CALIB', '−12 à +12 dB (déf. 0)', 'Trim d\'entrée compensé en sortie (voir § 3).'),
  ('DC', '0 – 10 (déf. 5)', 'Seuil DC (polarisation) : dureté de la courbe, de limiteur dur (0) à compression douce (10).'),
  ('OUT', '−12 à +12 dB (déf. 0)', 'Gain de sortie.'),
  ('CLASSIC / VINTAGE', 'interrupteur', 'VINTAGE : coupe-bas sous 100 Hz et coupe-haut au-dessus de 10 kHz très doux (3 dB/oct), avec +2 dB de compensation.'),
 ],
)
RM670['EN'] = dict(
 sub="Variable-mu tube stereo limiter inspired by the Fairchild 670",
 cap="The RM670 panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RM670</b> is inspired by the Fairchild 670, the tube stereo limiter of 1950s and 1960s studios that became a mastering and bus "
   "reference. Two full channels (left and right, or Mid and Side), each with its own input gain, threshold, time constant and VU meter. "
   "The sound is thick and smooth, and the compression stays discreet even when it works hard.",
   "IMAGE",
   "It is based on <b>variable-mu tubes</b>: the control voltage changes the tubes' slope, hence their gain. The ratio <b>rises with the "
   "reduction</b>: almost 1:1 at first, up to about 20:1 in deep limiting, with a very gradual curve. The side-chain is feedback (taken after "
   "the gain stage) and detects peaks. Distortion, mostly 3rd harmonic, rises gently with the reduction, as on the unit.",
   "<b>Signal flow</b>: input → CALIB → (Mid/Side matrix) → INPUT GAIN → variable-mu stage (ANALOG) → (back to left / right) → OUT → "
   "VINTAGE filters → CALIB compensation → 0 dBFS clipper. Latency: zero.",
  ]),
  ('2. Installation', install_en('RM670') + [presets_en("<b>Master Warmer</b> and <b>Oldies Buss</b>")]),
  ('3. Calibration', [p % 'RM670' if '%s' in p else p for p in CAL_EN] + [
   "Reference: <b>THRESHOLD at 10</b> and <b>DC at 5</b> give the unit's factory curve: limiting starts around +2 dBu (−20 dBFS RMS), then "
   "the output only rises about 2 dB while the input rises 15 dB. <b>INPUT GAIN at 10</b> = unity gain.",
  ]),
  ('4. Channel controls', ['TABLE']),
  ('5. Time constants', [
   "The <b>TIME CONSTANT</b> selector has six fixed positions, like the original. Positions 5 and 6 have a programme-dependent release: "
   "fast after an isolated peak, much slower when peaks repeat.",
   'TABLE3',
  ]),
  ('6. Common controls', ['TABLE4']),
  ('7. Mouse and keyboard', None),
  ('8. Getting started', [
   "<b>1.</b> Leave INPUT GAIN at 10 (+0 dB), TIME CONSTANT on 3 and the meters on <b>GR</b>. <b>2.</b> Set <b>THRESHOLD</b> until you see "
   "1 to 3 dB of reduction on a bus, more on a single source. <b>3.</b> Switch to <b>OUT</b> and make up the level with <b>OUT</b> at the "
   "bottom of the panel.",
   "Starting points (adjust by ear):",
   "BUL:<b>Mix bus or mastering</b>: LINK S.C. and LINK CTRL on, TIME CONSTANT 5 or 6, 1 to 2 dB of reduction. The auto release keeps the mix alive.",
   "BUL:<b>Vocals, bass</b>: TIME CONSTANT 2 or 3, 3 to 6 dB.",
   "BUL:<b>Drums, room</b>: TIME CONSTANT 1, plenty of reduction for a denser sound.",
   "BUL:<b>Mid/Side</b>: AGC on MID/SIDE, then more compression on the Side channel (bottom) to hold the space, or on the Mid channel (top) "
   "to hold the centre (vocals, bass, kick).",
   "BUL:<b>Colour</b>: with THRESHOLD at 0 there is no limiting, the signal only goes through the tube stage (with ANALOG and VINTAGE for "
   "more character).",
  ]),
  ('9. FAQ', [
   "QA:What does DC do?|It is the bias of the variable-mu stage. Towards 0, the limiting point is sharper (hard limiter); towards 10, "
   "compression starts earlier and more gently. 5 is the factory setting.",
   "QA:LINK S.C. or LINK CTRL?|LINK S.C. links the <b>control</b> of both channels: they always compress by the same amount, the stereo image "
   "does not move. LINK CTRL links the <b>knobs</b>: the bottom channel follows the top channel's settings. On a stereo bus, turn both on.",
   "QA:Why does the level change a little with VINTAGE?|The filters remove a little low and high end; +2 dB of make-up is applied to keep "
   "a similar perceived level.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('INPUT GAIN', '0 – 20 (def. 10)', '1 dB stepped attenuator, scaled in dB of attenuation: 0 = +10 dB, 10 = unity gain, 20 = −10 dB. The dB value is shown below.'),
  ('THRESHOLD', '0 – 10 (def. 8)', 'Side-chain gain: each step gives about 2.5 dB more limiting. At 0, no limiting (plain tube stage).'),
  ('TIME CONSTANT', '1 – 6 (def. 3)', 'Attack and release (see § 5).'),
  ('METERING', 'IN / GR / OUT', 'Click = next position: input level, gain reduction or output level on the channel VU meter (0 VU = −18 dBFS).'),
 ],
 hd3=('Position', 'Attack', 'Release'),
 rows3=[('1', '0.2 ms', '0.3 s'), ('2', '0.2 ms', '0.8 s'), ('3', '0.4 ms', '2 s'), ('4', '0.8 ms', '5 s'),
        ('5', '0.4 ms', 'auto: 2 s after an isolated peak, up to 10 s for repeated peaks'),
        ('6', '0.2 ms', 'auto: 0.3 s after an isolated peak, 10 s for repeated peaks, ~25 s for a sustained level')],
 hd4=('Control', 'Range', 'Effect'),
 rows4=[
  ('AGC', 'LEFT-RIGHT / MID-SIDE', 'Two limiters left and right, or Mid/Side matrix: top channel = Mid (L+R)/2, bottom channel = Side (L−R)/2. Channel titles change accordingly.'),
  ('LINK S.C.', 'on / off', 'One common control for both channels (same gain reduction).'),
  ('LINK CTRL', 'on / off', 'The bottom channel takes the top channel\'s settings.'),
  ('ANALOG', 'on / off', 'Slight input saturation.'),
  ('CALIB', '−12 to +12 dB (def. 0)', 'Input trim compensated at the output (see § 3).'),
  ('DC', '0 – 10 (def. 5)', 'DC threshold (bias): curve hardness, from hard limiter (0) to soft compression (10).'),
  ('OUT', '−12 to +12 dB (def. 0)', 'Output gain.'),
  ('CLASSIC / VINTAGE', 'switch', 'VINTAGE: very gentle (3 dB/oct) low cut below 100 Hz and high cut above 10 kHz, with +2 dB of make-up.'),
 ],
)

# ---------------------------------------------------------------- RM1176
P1176 = "<b>Dr Pepper</b>, <b>CLA Vox</b>, <b>Samara Vox</b>, <b>Bones Howe</b>, <b>All Buttons In</b>, <b>Snare Punch</b>, <b>Kick Tight</b>"
RM1176 = dict(name='RM1176', img='rm1176_face.png', version='1.6')
RM1176['FR'] = dict(
 sub="Compresseur / limiteur FET inspiré du 1176",
 cap="La façade de RM1176 (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RM1176</b> s'inspire du 1176LN, le limiteur à transistor FET le plus utilisé en studio. Attaque et relâchement ultra-rapides, quatre "
   "ratios et le fameux mode « tous boutons enfoncés » : il donne de l'énergie et de la présence aux voix, aux batteries, aux basses et aux "
   "guitares, de la compression discrète à l'écrasement assumé.",
   "IMAGE",
   "La compression se règle comme sur l'appareil : on <b>monte INPUT</b> pour envoyer plus de signal vers un seuil fixe, et on compense avec "
   "<b>OUTPUT</b>. Les ratios élevés ont un seuil plus haut et un genou plus franc. L'étage de sortie est en classe A, avec une légère "
   "couleur de transfo et un petit éclat dans l'aigu.",
   "<b>Chaîne du signal</b> : entrée → CALIB → INPUT (ANALOG) → transfo d'entrée → FET (détection, ATTACK, RELEASE, RATIO, PUNCH) → OUTPUT → "
   "compensation du CALIB → écrêteur 0 dBFS. Latence : zéro.",
  ]),
  ('2. Installation', install_fr('RM1176') + [presets_fr(P1176)]),
  ('3. Calibration', [p % 'RM1176' if '%s' in p else p for p in CAL_FR] + [
   "Repère : <b>INPUT à 24</b> et ratio <b>4:1</b>, une sinusoïde à 0 VU (−18 dBFS RMS) est juste au seuil. Les autres ratios relèvent le "
   "seuil : +2 dB en 8:1, +4 dB en 12:1, +6 dB en 20:1 ; en ALL il est 2 dB plus bas. <b>INPUT et OUTPUT à 24</b> = gain unitaire.",
  ]),
  ('4. Réglages', ['TABLE']),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "<b>1.</b> Choisissez un ratio (4 pour commencer) et mettez le vumètre sur <b>GR</b>. <b>2.</b> Montez <b>INPUT</b> jusqu'à la réduction "
   "voulue. <b>3.</b> Baissez <b>OUTPUT</b> d'autant pour revenir au niveau d'origine. Rappel : comme sur l'original, <b>ATTACK et RELEASE "
   "sont plus rapides vers 7</b>.",
   "Points de départ (à ajuster à l'oreille) :",
   "BUL:<b>Voix</b> : 4:1, ATTACK 3 à 4, RELEASE 5 à 7, 3 à 7 dB de réduction.",
   "BUL:<b>Basse</b> : 4:1 ou 8:1, ATTACK 2 à 3, RELEASE 3 à 4 pour suivre les notes sans les déformer.",
   "BUL:<b>Batterie, room</b> : <b>ALL</b>, ATTACK et RELEASE rapides (6 à 7) : son écrasé et agressif, à mélanger en parallèle.",
   "BUL:<b>Caisse claire, grosse caisse</b> : PUNCH allumé, l'attaque est ralentie de 33 ms et laisse passer le coup avant de compresser.",
   "BUL:<b>Couleur seule</b> : ATTACK sur <b>OFF</b> coupe la compression, le signal traverse l'étage FET et les transfos.",
  ]),
  ('7. Questions fréquentes', [
   "QA:Quelle différence entre ALL et 20:1 ?|ALL simule tous les boutons de ratio enfoncés en même temps : ratio d'environ 16:1, seuil plus bas, "
   "attaque plus lente, relâchement plus rapide et beaucoup plus de distorsion du FET. C'est un effet de couleur, pas seulement plus de compression.",
   "QA:STEREO LINK ?|Allumé (par défaut), les deux canaux reçoivent la même réduction de gain et l'image stéréo reste stable ; comme sur deux "
   "appareils reliés, l'attaque la plus rapide est un peu ralentie. Éteint, chaque canal est compressé seul.",
   "QA:Le son devient dur sur les crêtes.|Ralentissez l'attaque (vers 1 à 3) ou allumez PUNCH ; vérifiez aussi que OUTPUT n'envoie pas le "
   "signal dans l'écrêteur de sécurité à 0 dBFS.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('INPUT', '0 – 48 (déf. 24)', 'Niveau envoyé vers le seuil fixe : 1 dB par graduation, 24 = 0 dB. Plus haut = plus de compression. Sous 4, l\'entrée s\'éteint progressivement.'),
  ('OUTPUT', '0 – 48 (déf. 24)', 'Gain de sortie : 1 dB par graduation, 24 = 0 dB.'),
  ('ATTACK', 'OFF, 1 – 7 (déf. 3,5)', 'De 800 µs (1, le plus lent) à 20 µs (7, le plus rapide). OFF : pas de compression, couleur seule.'),
  ('RELEASE', '1 – 7 (déf. 4)', 'De 1,1 s (1, le plus lent) à 50 ms (7, le plus rapide).'),
  ('RATIO', '4 / 8 / 12 / 20 / ALL', 'Clic sur un bouton. 4:1 (genou doux) à 20:1 (genou franc, seuil plus haut). ALL : mode tous boutons enfoncés.'),
  ('GR / OUT / IN / OFF', 'boutons', 'Mode du vumètre : réduction de gain, sortie, entrée (après CALIB), ou repos. OUT et IN : 0 VU = +4 dBu = −18 dBFS.'),
  ('STEREO LINK', 'on / off (déf. on)', 'Même réduction de gain pour les deux canaux. Éteint : « Dual Mono ».'),
  ('ANALOG', 'on / off', 'Saturation très légère de l\'étage d\'entrée (harmoniques 2 et 3).'),
  ('PUNCH', 'on / off', 'Ajoute 33 ms à l\'attaque : les transitoires passent avant la compression.'),
  ('CALIB', '−12 à +12 dB (déf. 0)', 'Trim d\'entrée compensé en sortie (voir § 3).'),
 ],
)
RM1176['EN'] = dict(
 sub="FET compressor / limiter inspired by the 1176",
 cap="The RM1176 panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RM1176</b> is inspired by the 1176LN, the most widely used FET limiter in the studio. Ultra-fast attack and release, four ratios and "
   "the famous \"all buttons in\" mode: it brings energy and presence to vocals, drums, bass and guitars, from discreet compression to "
   "full-on squashing.",
   "IMAGE",
   "Compression is set as on the unit: you <b>raise INPUT</b> to send more signal into a fixed threshold, and make up with <b>OUTPUT</b>. "
   "Higher ratios have a higher threshold and a harder knee. The output stage is class A, with a slight transformer colour and a little "
   "high-end sparkle.",
   "<b>Signal flow</b>: input → CALIB → INPUT (ANALOG) → input transformer → FET (detection, ATTACK, RELEASE, RATIO, PUNCH) → OUTPUT → CALIB "
   "compensation → 0 dBFS clipper. Latency: zero.",
  ]),
  ('2. Installation', install_en('RM1176') + [presets_en(P1176)]),
  ('3. Calibration', [p % 'RM1176' if '%s' in p else p for p in CAL_EN] + [
   "Reference: <b>INPUT at 24</b> and ratio <b>4:1</b>, a sine at 0 VU (−18 dBFS RMS) sits right at the threshold. Other ratios raise the "
   "threshold: +2 dB at 8:1, +4 dB at 12:1, +6 dB at 20:1; in ALL it is 2 dB lower. <b>INPUT and OUTPUT at 24</b> = unity gain.",
  ]),
  ('4. Controls', ['TABLE']),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "<b>1.</b> Pick a ratio (4 to start) and set the meter to <b>GR</b>. <b>2.</b> Raise <b>INPUT</b> to the reduction you want. <b>3.</b> Lower "
   "<b>OUTPUT</b> by the same amount to get back to the original level. Reminder: as on the original, <b>ATTACK and RELEASE are faster "
   "towards 7</b>.",
   "Starting points (adjust by ear):",
   "BUL:<b>Vocals</b>: 4:1, ATTACK 3 to 4, RELEASE 5 to 7, 3 to 7 dB of reduction.",
   "BUL:<b>Bass</b>: 4:1 or 8:1, ATTACK 2 to 3, RELEASE 3 to 4 to follow the notes without distorting them.",
   "BUL:<b>Drums, room</b>: <b>ALL</b>, fast ATTACK and RELEASE (6 to 7): crushed, aggressive sound, to blend in parallel.",
   "BUL:<b>Snare, kick</b>: PUNCH on, the attack is slowed by 33 ms and lets the hit through before compressing.",
   "BUL:<b>Colour only</b>: ATTACK on <b>OFF</b> turns compression off, the signal goes through the FET stage and transformers.",
  ]),
  ('7. FAQ', [
   "QA:What is the difference between ALL and 20:1?|ALL simulates every ratio button pressed at once: ratio about 16:1, lower threshold, slower "
   "attack, faster release and much more FET distortion. It is a colour effect, not just more compression.",
   "QA:STEREO LINK?|On (default), both channels get the same gain reduction and the stereo image stays stable; as with two linked units, the "
   "fastest attack is slowed slightly. Off, each channel is compressed on its own.",
   "QA:The sound gets harsh on peaks.|Slow the attack down (towards 1 to 3) or turn PUNCH on; also check that OUTPUT is not driving the signal "
   "into the 0 dBFS safety clipper.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('INPUT', '0 – 48 (def. 24)', 'Level sent into the fixed threshold: 1 dB per step, 24 = 0 dB. Higher = more compression. Below 4, the input fades out.'),
  ('OUTPUT', '0 – 48 (def. 24)', 'Output gain: 1 dB per step, 24 = 0 dB.'),
  ('ATTACK', 'OFF, 1 – 7 (def. 3.5)', 'From 800 µs (1, slowest) to 20 µs (7, fastest). OFF: no compression, colour only.'),
  ('RELEASE', '1 – 7 (def. 4)', 'From 1.1 s (1, slowest) to 50 ms (7, fastest).'),
  ('RATIO', '4 / 8 / 12 / 20 / ALL', 'Click a button. 4:1 (soft knee) to 20:1 (hard knee, higher threshold). ALL: all-buttons-in mode.'),
  ('GR / OUT / IN / OFF', 'buttons', 'VU meter mode: gain reduction, output, input (after CALIB), or rest. OUT and IN: 0 VU = +4 dBu = −18 dBFS.'),
  ('STEREO LINK', 'on / off (def. on)', 'Same gain reduction for both channels. Off: "Dual Mono".'),
  ('ANALOG', 'on / off', 'Very slight input-stage saturation (2nd and 3rd harmonics).'),
  ('PUNCH', 'on / off', 'Adds 33 ms to the attack: transients get through before compression.'),
  ('CALIB', '−12 to +12 dB (def. 0)', 'Input trim compensated at the output (see § 3).'),
 ],
)

# ---------------------------------------------------------------- RM1982clip
RM1982clip = dict(name='RM1982clip', img='rm1982clip_face.png', version='1.7')
RM1982clip['FR'] = dict(
 sub="Écrêteur (clipper) de la série 1982",
 cap="La façade de RM1982clip (rendu par le code du plug-in, couleur verte, réglages par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RM1982clip</b> est un écrêteur simple et transparent : tout ce qui dépasse le seuil est coupé net, ou arrondi si l'on règle un genou. "
   "On s'en sert pour raboter les crêtes d'une batterie, gagner du volume sur un bus ou un master, ou tenir des transitoires qu'un "
   "compresseur laisserait passer. Contrairement à un compresseur, il n'y a ni attaque ni relâchement : l'écrêtage est instantané.",
   "IMAGE",
   "<b>Chaîne du signal</b> : entrée → IN GAIN → écrêtage (THRESHOLD, KNEE) → OUT GAIN → écrêteur de sécurité 0 dBFS. Pas de calibration "
   "analogique ni de couleur : c'est un outil numérique. Latence nulle, sauf avec <b>HQ</b> (voir plus bas).",
   "L'écran à droite montre la <b>courbe de transfert</b> en petit et la <b>forme d'onde</b> qui défile : en gris avant l'écrêtage (en rouge "
   "la partie au-dessus du seuil), en cyan après. Le trait horizontal marque le seuil. La barre <b>CLIP</b> donne la réduction de crête "
   "en dB (de 0 à 18).",
  ]),
  ('2. Installation', install_fr('RM1982clip') + [
   "Pas de presets d'usine : utilisez le bouton <b>+</b> (Presets) de la fenêtre d'effet de REAPER. Tous les réglages sont automatisables."]),
  ('3. Réglages', ['TABLE']),
  ('4. HQ et latence', [
   "L'écrêtage crée des harmoniques au-delà de la moitié de la fréquence d'échantillonnage, qui se replient dans l'audible (repliement, "
   "« aliasing ») : un grain métallique dans l'aigu quand on écrête fort. <b>HQ</b> double la fréquence de calcul et réduit beaucoup ce "
   "repliement, au prix de <b>46 échantillons de latence</b>, que REAPER compense automatiquement.",
   "BUL:<b>HQ éteint</b> (défaut) : latence nulle, idéal en enregistrement ou sur scène, ou pour un écrêtage léger.",
   "BUL:<b>HQ allumé</b> : conseillé au mixage et au mastering, dès que l'on écrête de plus de quelques dB.",
  ]),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "<b>1.</b> Laissez THRESHOLD à 0 dBFS. <b>2.</b> Montez <b>IN GAIN</b> jusqu'à ce que la barre CLIP indique 1 à 3 dB sur les crêtes. "
   "<b>3.</b> Écoutez en contournant le plug-in : si l'aigu se durcit, montez <b>KNEE</b> ou allumez HQ. <b>4.</b> Si besoin, baissez "
   "<b>OUT GAIN</b> pour comparer à niveau égal.",
   "Autre méthode : laissez IN GAIN à 0 et descendez <b>THRESHOLD</b> pour fixer un plafond, puis remontez OUT GAIN du même nombre de dB.",
   "Points de départ (à ajuster à l'oreille) :",
   "BUL:<b>Batterie (bus ou caisse claire)</b> : KNEE 0 à 25 %, 2 à 4 dB d'écrêtage : plus de densité sans perdre l'attaque.",
   "BUL:<b>Master, avant le limiteur</b> : KNEE 25 à 50 %, HQ allumé, 1 à 2 dB : le limiteur qui suit travaille moins.",
   "BUL:<b>Basse</b> : KNEE 50 à 100 % pour un écrêtage doux qui ressemble à une légère saturation.",
  ]),
  ('7. Questions fréquentes', [
   "QA:Le genou fait-il dépasser le seuil ?|Non. Le genou arrondit la courbe <b>sous</b> le seuil (à 100 %, dès 12 dB en dessous) ; le "
   "plafond n'est jamais dépassé.",
   "QA:Le niveau de sortie peut-il dépasser 0 dBFS ?|Non : après OUT GAIN, l'écrêteur de sécurité de la famille ReNo Mellow coupe à 0 dBFS. "
   "Si vous montez OUT GAIN au-dessus de ce que le seuil laisse passer, c'est lui qui écrête, sans genou ni HQ : préférez régler le seuil.",
   "QA:Pourquoi l'écran est-il vide ?|Il n'affiche la forme d'onde que pendant la lecture.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('IN GAIN', '−12 à +24 dB (déf. 0)', 'Volume avant l\'écrêtage. Plus haut = plus d\'écrêtage pour un même seuil.'),
  ('THRESHOLD', '−24 à 0 dBFS (déf. 0)', 'Plafond où l\'écrêtage commence.'),
  ('KNEE', '0 – 100 % (déf. 25)', 'Forme de la courbe sous le seuil : 0 % = écrêtage dur (HARD), 100 % = courbe douce dès 12 dB sous le seuil (SOFT). Réduit les artefacts aigus.'),
  ('OUT GAIN', '−24 à +12 dB (déf. 0)', 'Volume après l\'écrêtage.'),
  ('HQ', 'on / off (déf. off)', 'Suréchantillonnage ×2 : écrêtage plus propre, 46 échantillons de latence (voir § 4).'),
 ],
)
RM1982clip['EN'] = dict(
 sub="Clipper from the 1982 series",
 cap="The RM1982clip panel (rendered from the plug-in code, green colour, default settings, no signal).",
 S=[
  ('1. Overview', [
   "<b>RM1982clip</b> is a simple, transparent clipper: anything above the threshold is cut off cleanly, or rounded if you dial in a knee. "
   "Use it to shave drum peaks, gain loudness on a bus or master, or hold transients a compressor would let through. Unlike a compressor, "
   "there is no attack or release: clipping is instantaneous.",
   "IMAGE",
   "<b>Signal flow</b>: input → IN GAIN → clipping (THRESHOLD, KNEE) → OUT GAIN → 0 dBFS safety clipper. No analogue calibration or colour: "
   "it is a digital tool. Zero latency, except with <b>HQ</b> (see below).",
   "The display on the right shows a small <b>transfer curve</b> and the scrolling <b>waveform</b>: grey before clipping (the part above "
   "the threshold in red), cyan after. The horizontal line marks the threshold. The <b>CLIP</b> bar shows the peak reduction in dB (0 to 18).",
  ]),
  ('2. Installation', install_en('RM1982clip') + [
   "No factory presets: use the <b>+</b> (Presets) button of the REAPER FX window. Every setting can be automated."]),
  ('3. Controls', ['TABLE']),
  ('4. HQ and latency', [
   "Clipping creates harmonics above half the sample rate, which fold back into the audible range (aliasing): a metallic grain in the highs "
   "when clipping hard. <b>HQ</b> doubles the processing rate and greatly reduces this aliasing, at the cost of <b>46 samples of latency</b>, "
   "which REAPER compensates automatically.",
   "BUL:<b>HQ off</b> (default): zero latency, ideal for recording or live, or for light clipping.",
   "BUL:<b>HQ on</b>: recommended for mixing and mastering, as soon as you clip by more than a few dB.",
  ]),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "<b>1.</b> Leave THRESHOLD at 0 dBFS. <b>2.</b> Raise <b>IN GAIN</b> until the CLIP bar shows 1 to 3 dB on the peaks. <b>3.</b> Listen while "
   "bypassing the plug-in: if the highs harden, raise <b>KNEE</b> or turn HQ on. <b>4.</b> If needed, lower <b>OUT GAIN</b> to compare at "
   "equal level.",
   "Other method: leave IN GAIN at 0 and lower <b>THRESHOLD</b> to set a ceiling, then raise OUT GAIN by the same number of dB.",
   "Starting points (adjust by ear):",
   "BUL:<b>Drums (bus or snare)</b>: KNEE 0 to 25 %, 2 to 4 dB of clipping: more density without losing the attack.",
   "BUL:<b>Master, before the limiter</b>: KNEE 25 to 50 %, HQ on, 1 to 2 dB: the following limiter works less.",
   "BUL:<b>Bass</b>: KNEE 50 to 100 % for soft clipping that sounds like mild saturation.",
  ]),
  ('7. FAQ', [
   "QA:Does the knee go past the threshold?|No. The knee rounds the curve <b>below</b> the threshold (at 100 %, from 12 dB below); the ceiling "
   "is never exceeded.",
   "QA:Can the output go above 0 dBFS?|No: after OUT GAIN, the ReNo Mellow family safety clipper cuts at 0 dBFS. If you push OUT GAIN beyond "
   "what the threshold lets through, that clipper does the clipping, with no knee or HQ: set the threshold instead.",
   "QA:Why is the display empty?|It only shows the waveform during playback.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('IN GAIN', '−12 to +24 dB (def. 0)', 'Level before clipping. Higher = more clipping for the same threshold.'),
  ('THRESHOLD', '−24 to 0 dBFS (def. 0)', 'Ceiling where clipping starts.'),
  ('KNEE', '0 – 100 % (def. 25)', 'Curve shape below the threshold: 0 % = hard clipping (HARD), 100 % = soft curve from 12 dB below the threshold (SOFT). Reduces high-frequency artefacts.'),
  ('OUT GAIN', '−24 to +12 dB (def. 0)', 'Level after clipping.'),
  ('HQ', 'on / off (def. off)', '×2 oversampling: cleaner clipping, 46 samples of latency (see § 4).'),
 ],
)

KB.update({
 'RM670': ("Réglages saisissables : INPUT GAIN, THRESHOLD, TIME CONSTANT des deux voies, CALIB et DC. Clic sur METERING ou AGC = position suivante.",
           "Typable controls: INPUT GAIN, THRESHOLD, TIME CONSTANT of both channels, CALIB and DC. Click METERING or AGC = next position."),
 'RM1176': ("Réglages saisissables : INPUT, OUTPUT, ATTACK (<b>off</b> = OFF), RELEASE, CALIB.",
            "Typable controls: INPUT, OUTPUT, ATTACK (<b>off</b> = OFF), RELEASE, CALIB."),
 'RM1982clip': ("Réglages saisissables : IN GAIN, THRESHOLD, KNEE, OUT GAIN.", "Typable controls: IN GAIN, THRESHOLD, KNEE, OUT GAIN."),
})
TM.update({
 'RM670': ("Fairchild est une marque déposée de son propriétaire.", "Fairchild is a registered trademark of its owner."),
 'RM1176': ("1176 est une marque d'Universal Audio, Inc.", "1176 is a trademark of Universal Audio, Inc."),
 'RM1982clip': ("", ""),
})

if __name__ == '__main__':
    for P in (RM670, RM1176, RM1982clip):
        for lang in ('FR', 'EN'): print(build(P, lang))
