# Manuel commun des versions Rack : RM550bRack, RM9000JEQRack, RMdevilQRack, RMeq4Rack, RMGbussRack, RM9000JDYNRack (FR / EN)
# python3 make_manual_rack.py (dans plugins/) -> RMRack/RMRack_manuel_FR.pdf, RMRack_manual_EN.pdf ; mise en page de make_manual_dyn.py
from make_manual_dyn import REPO, PKG, TM, build
N = [('RM550bRack', 'EQ'), ('RM9000JEQRack', 'EQ'), ('RMdevilQRack', 'EQ'), ('RMeq4Rack', 'EQ'), ('RMGbussRack', 'Dynamics'), ('RM9000JDYNRack', 'Dynamics')]
LK = ', '.join("<b><link href='%s%s.ReaperPkg' color='#2a9d8f'>%s</link></b>" % (PKG, n, n) for n, _ in N)
P5 = ("Male Vocal, Female Vocal, Speech, Acoustic Guitar, Electric Guitar, Piano, Keys Pad, Bass, Kick, Snare, Toms, Overheads")
PD = ("Vocal Silk, Vocal Forward, Kick Thump, Snare Fat Crack, Toms Round, Overheads Sheen, Bass Growl, Electric Guitar Bite, "
      "Acoustic Sparkle, Piano Clarity, Mix Bus Glue, Hot &amp; Dirty")
PG = "Modern Buss, Classic Buss, Drums Buss, PheryPeri, Vintage Buss"
R = dict(name='RMRack', img='rm550brack_face.png', version='1.1')
R['FR'] = dict(
 sub="Les versions rack 19 pouces : RM550b, RM9000JEQ, RMdevilQ, RMeq4, RMGbuss et RM9000JDYN",
 cap='', hd=('Réglage', 'Plage', 'Effet'),
 S=[
  ('1. Présentation', [
   "Les plug-ins <b>Rack</b> sont six RM existants avec une façade <b>horizontale au format rack 19 pouces</b>. Large et basse, elle tient dans le "
   "docker du bas de REAPER, là où une façade verticale oblige à agrandir la fenêtre.",
   "BUL:<b>Le son est le même</b> : le code audio est identique à celui de la version verticale, avec les mêmes réglages et les mêmes presets d'usine.",
   "BUL:<b>Les versions verticales restent disponibles.</b> Vos projets existants ne changent pas ; les deux versions peuvent être installées ensemble.",
   "BUL:<b>Les EQ se lisent de gauche à droite</b> : grave à gauche, aigu à droite.",
  ]),
  ('2. Installation', [
   "BUL:<b>ReaPack</b> : ajoutez le dépôt ReNo Mellow (<i>%s</i>), puis Extensions &gt; ReaPack &gt; Browse packages, cherchez « Rack », clic droit "
   "&gt; Install, puis Apply. Les EQ sont dans la catégorie <b>EQ</b>, RMGbuss Rack et RM9000JDYN Rack dans <b>Dynamics</b>." % REPO,
   "BUL:<b>Sans ReaPack</b> : téléchargez les paquets voulus et glissez-les un par un dans la fenêtre de REAPER : %s." % LK,
   "Dans la liste des effets, cherchez « Rack » (F5 pour rafraîchir la liste).",
  ]),
  ('3. Dans le docker du bas', [
   "<b>1.</b> Ouvrez la chaîne d'effets de la piste (bouton FX). <b>2.</b> Clic droit sur la barre de titre, puis <b>Dock FX window in Docker</b>. "
   "<b>3.</b> Réglez la hauteur du docker : la façade suit la place disponible et reste centrée.",
   "REAPER ancre la chaîne d'effets complète, pas la fenêtre flottante d'un seul plug-in. Pour que chaque nouvelle chaîne s'ouvre directement dans le docker, "
   "cochez <b>Auto-dock new FX chain windows</b> dans Preferences &gt; Plug-ins.",
   "Repère : la façade est environ 5,5 fois plus large que haute. Une hauteur de 200 à 260 pixels donne des textes confortables.",
  ]),
  ('4. Souris et clavier', ['TAB:ui', 'PB']),
  ('5. RM550b Rack', ['IMG:rm550brack_face.png|RM550b Rack, réglages par défaut (rendu par le code du plug-in).',
   "Égaliseur discret 4 bandes à Q proportionnel : large aux petits gains, plus serré à fond. Chaque bouton est double : la jupe grise règle le gain, "
   "le capuchon bleu la fréquence.", 'TAB:t5', "Presets : %s." % P5]),
  ('6. RM9000JEQ Rack', ['IMG:rm9000jeqrack_face.png|RM9000JEQ Rack, réglages par défaut.',
   "Section EQ et filtres d'une tranche de console. Pour chaque bande, le gain est en haut et la fréquence en bas. Les vumètres d'entrée et de sortie sont à droite.",
   'TAB:t9', "Presets : %s." % P5, 'PB']),
  ('7. RMdevilQ Rack', ['IMG:rmdevilqrack_face.png|RMdevilQ Rack, réglages par défaut.',
   "Égaliseur à l'anglaise très coloré : plus on pousse les bandes, plus il sature, en douceur. HEAT dose cette couleur sans changer le niveau.",
   'TAB:td', "Presets : %s." % PD]),
  ('8. RMeq4 Rack', ['IMG:rmeq4rack_face.png|RMeq4 Rack, réglages par défaut.',
   "Égaliseur 6 bandes très propre, avec un Air Band pour des aigus soyeux. La valeur sous chaque bande est le gain réel obtenu.",
   'TAB:t4', "Pas de presets d'usine : enregistrez les vôtres avec le bouton <b>+</b> de la fenêtre d'effet.", 'PB']),
  ('9. RMGbuss Rack', ['IMG:rmgbussrack_face.png|RMGbuss Rack, réglages par défaut.',
   "Compresseur de bus VCA pour « coller » un mix ou un bus de batterie. Point de départ : ratio 4:1, ATTACK 10 ou 30 ms, RELEASE Auto, puis baissez THRESHOLD "
   "jusqu'à 2 à 4 dB sur le vumètre.", 'TAB:tg', "Presets : %s." % PG]),
  ('10. RM9000JDYN Rack', ['IMG:rm9000jdynrack_face.png|RM9000JDYN Rack, réglages par défaut.',
   "Section dynamique d'une tranche de console : compresseur / limiteur à gauche, gate / expandeur à droite. Même format que RM9000JEQ Rack : les deux façades s'alignent. "
   "Les bandeaux <b>COMP</b> et <b>GATE / EXP</b> sont des boutons : un clic contourne la section.", 'TAB:tj',
   "Pas de presets d'usine : enregistrez les vôtres avec le bouton <b>+</b> de la fenêtre d'effet."]),
  ('11. Réglages communs', [
   "BUL:<b>CALIB</b> (−12 à +12 dB) : trim d'entrée compensé en sortie. Il change la façon dont le circuit travaille, pas le volume. Calibration : 0 VU = +4 dBu = −18 dBFS.",
   "BUL:<b>OUT</b> (−12 à +12 dB, sur les EQ et RM9000JDYN Rack) : volume de sortie propre.",
   "BUL:<b>HQ</b> (sur les EQ) : suréchantillonnage ×2, avec 46 échantillons de latence compensés par REAPER. Éteint par défaut : latence nulle.",
   "BUL:Un écrêteur de sécurité invisible coupe à 0 dBFS en sortie.",
  ]),
  ('12. Questions fréquentes', [
   "QA:Quelle version choisir ?|Le son est le même. Prenez la version rack pour le docker du bas, la verticale pour une fenêtre haute ou un docker latéral.",
   "QA:Le texte est trop petit.|Augmentez la hauteur du docker, ou ouvrez le plug-in en fenêtre flottante et tirez le coin.",
   "API, SSL, Chandler et Maag sont des marques de leurs propriétaires respectifs, auxquels ReNo Mellow n'est pas affilié ; les noms décrivent seulement les appareils qui ont inspiré les plug-ins.",
  ]),
 ],
 ui=[('Glisser vers le haut / le bas', '', 'Tourner un potard. <b>Maj</b> enfoncé = réglage fin.'),
     ('Ctrl-clic', 'Cmd-clic sur Mac', 'Valeur par défaut (sauf les fréquences à crans de RM550b Rack et RMdevilQ Rack).'),
     ('Double-clic', 'sur un potard', 'Saisie au clavier : tapez la valeur, <b>Entrée</b> valide, <b>Échap</b> annule. Virgule ou point.'),
     ('Clic', 'bouton ou inverseur', 'Bascule le réglage. Sur RMGbuss Rack, un clic sur une graduation la choisit.'),
     ('Double-clic', 'sur le nom', 'Accent vert ou orange (RM9000JEQ, RM9000JDYN, RMeq4 : sur « RM » ; RMGbuss : sur le nom).')],
 t5=[('Gain (jupe grise)', '0, ±2, 4, 6, 9, 12 dB', 'Gain de la bande, par crans.'),
     ('LF', '30 à 400 Hz', 'Cloche ou shelf (inverseur à gauche de la bande).'),
     ('LMF', '75 Hz à 1 kHz', 'Cloche.'), ('HMF', '800 Hz à 12,5 kHz', 'Cloche.'),
     ('HF', '2,5 à 20 kHz', 'Cloche ou shelf (inverseur à gauche de la bande).'),
     ('IN', 'on / off (déf. on)', 'Met l\'EQ en service ; la couleur reste active.'),
     ('COLOR', 'on / off (déf. on)', 'Caractère de l\'ampli discret et du transfo de sortie.')],
 t9=[('HPF', 'OUT, 20 à 600 Hz (×3)', 'Coupe-bas 18 dB/oct.'), ('LPF', 'OUT, 30 à 3 kHz (/3)', 'Coupe-haut 12 dB/oct.'),
     ('LF', '40 à 600 Hz, ±15 dB', 'Shelf, ou cloche si SHELF est éteint.'),
     ('LMF', '200 Hz à 2,5 kHz (/3), ±20 dB', 'Médium à Q réglable (0,7 à 2,5).'), ('HMF', '600 Hz à 7 kHz (×3), ±20 dB', 'Médium à Q réglable (0,7 à 2,5).'),
     ('HF', '1,5 à 22 kHz, ±15 dB', 'Shelf, ou cloche si SHELF est éteint.'),
     ('VINTAGE', 'on / off', 'Courbes plus mordantes, filtres résonants, étage de sortie coloré.'),
     ('EQ BYPASS', 'on / off', 'Coupe les 4 bandes ; les filtres restent actifs.')],
 td=[('LOW CUT', '47, 82 ou 150 Hz', 'Coupe-bas 18 dB/oct ; les deux touches ensemble = 150 Hz.'),
     ('BASS', '60 ou 110 Hz, ±18 dB', 'Shelf grave.'), ('LO MID', 'OUT, 220 à 820 Hz', 'Médium à inductance, Q pointu ou large.'),
     ('HI MID', 'OUT, 1,2 à 8,2 kHz', 'Médium à inductance, Q pointu ou large.'), ('TREBLE', '12 kHz, ±18 dB', 'Shelf aigu.'),
     ('Graduations −6 à +6', '1 pas = 3 dB', 'Gains de toutes les bandes. En Q large, les médiums agissent moins.'),
     ('HEAT', '0 à 10 (déf. 5)', 'Quantité de couleur ; 5 = l\'appareil.'), ('BYPASS', 'inverseur', 'Contourne tout le circuit.')],
 t4=[('SUB, 40, 160, 650 Hz', '−5 à +5', 'Cloches fixes : larges en boost, plus serrées en cut.'), ('2.5 kHz', '−5 à +5', 'Shelf fixe.'),
     ('AIR BAND', 'OFF, 2,5 à 40 kHz', 'Fréquence du shelf d\'air.'), ('AIR GAIN', '0 à 10', 'Quantité d\'air (boost seulement).'),
     ('SIGNAL / PEAK', 'témoins', 'Présence du signal (−20 dBu) / crête en sortie (+21 dBu).'), ('IN/OUT', 'on / off (déf. on)', 'Met l\'EQ en service.')],
 tj=[('THRESH (comp)', '+10 à −20 dB', 'Seuil ; le gain de compensation automatique s\'affiche entre parenthèses.'), ('RATIO', 'OFF, puis jusqu\'à inf:1', 'Taux de compression.'),
     ('RELEASE', '0,1 à 4 s', 'Relâchement (un pour le compresseur, un pour le gate).'), ('PK', 'on / off', 'Détection crête à genou dur ; éteint : RMS à genou doux.'),
     ('FAST ATTK', 'on / off', 'Attaque rapide (une par section).'), ('THRESH (gate)', '−30 à +10 dB', 'Seuil d\'ouverture du gate.'),
     ('RANGE', 'OFF à 40 dB', 'Atténuation maximale ; à 0, le gate ne fait rien.'), ('HOLD', '0 à 300 ms', 'Maintien avant la fermeture.'),
     ('EXP', 'on / off', 'Expandeur 2:1 à la place du gate.'), ('IN / LINK / ANALOG', 'on / off', 'Mise en service / canaux liés / couleur analogique.'),
     ('GR / INPUT', 'LEDs', 'Réduction du gate (vert) et du compresseur (jaune, rouge) / niveau d\'entrée.')],
 tg=[('THRESHOLD', '−15 à +15 dB', 'Seuil.'), ('ATTACK', '0,1 à 30 ms (6 crans)', 'Temps d\'attaque.'), ('RATIO', '2:1, 4:1, 10:1', 'Taux de compression.'),
     ('RELEASE', '0,1 à 1,2 s, Auto', 'Temps de relâchement.'), ('MAKE-UP', '−5 à +15 dB', 'Gain après compression.'),
     ('SC FILTER', 'OFF à 500 Hz', 'Coupe-bas sur la détection seulement.'), ('MIX', '0 à 100 %', 'Compression parallèle.'),
     ('IN / ANALOG / MODERN', 'on / off', 'Mise en service / transfo d\'entrée / EQ de sortie −2 dB à 400 Hz.')],
)
R['EN'] = dict(
 sub="The 19-inch rack versions: RM550b, RM9000JEQ, RMdevilQ, RMeq4, RMGbuss and RM9000JDYN",
 cap='', hd=('Control', 'Range', 'Effect'),
 S=[
  ('1. Overview', [
   "The <b>Rack</b> plug-ins are six existing RMs with a <b>horizontal, 19-inch rack panel</b>. Wide and low, it fits REAPER's bottom docker, where a "
   "vertical panel forces you to enlarge the window.",
   "BUL:<b>Same sound</b>: the audio code is identical to the vertical version, with the same controls and the same factory presets.",
   "BUL:<b>The vertical versions remain available.</b> Your existing projects do not change; both versions can be installed together.",
   "BUL:<b>The EQs read from left to right</b>: lows on the left, highs on the right.",
  ]),
  ('2. Installation', [
   "BUL:<b>ReaPack</b>: add the ReNo Mellow repository (<i>%s</i>), then Extensions &gt; ReaPack &gt; Browse packages, search for \"Rack\", right-click "
   "&gt; Install, then Apply. The EQs are in the <b>EQ</b> category, RMGbuss Rack and RM9000JDYN Rack in <b>Dynamics</b>." % REPO,
   "BUL:<b>Without ReaPack</b>: download the packages you want and drag them one by one into the REAPER window: %s." % LK,
   "In the FX browser, search for \"Rack\" (F5 refreshes the list).",
  ]),
  ('3. In the bottom docker', [
   "<b>1.</b> Open the track's FX chain (FX button). <b>2.</b> Right-click the title bar, then <b>Dock FX window in Docker</b>. "
   "<b>3.</b> Set the docker height: the panel follows the available space and stays centred.",
   "REAPER docks the whole FX chain, not the floating window of a single plug-in. To have every new chain open straight in the docker, tick "
   "<b>Auto-dock new FX chain windows</b> in Preferences &gt; Plug-ins.",
   "Rule of thumb: the panel is about 5.5 times wider than it is high. A height of 200 to 260 pixels gives comfortable text.",
  ]),
  ('4. Mouse and keyboard', ['TAB:ui', 'PB']),
  ('5. RM550b Rack', ['IMG:rm550brack_face.png|RM550b Rack, default settings (rendered from the plug-in code).',
   "Discrete 4-band EQ with proportional Q: wide at small gains, tighter at full gain. Each knob is dual: the grey skirt sets the gain, the blue cap the frequency.",
   'TAB:t5', "Presets: %s." % P5]),
  ('6. RM9000JEQ Rack', ['IMG:rm9000jeqrack_face.png|RM9000JEQ Rack, default settings.',
   "EQ and filter section of a console channel. In each band, gain is at the top and frequency at the bottom. Input and output meters are on the right.",
   'TAB:t9', "Presets: %s." % P5, 'PB']),
  ('7. RMdevilQ Rack', ['IMG:rmdevilqrack_face.png|RMdevilQ Rack, default settings.',
   "Very coloured British-style EQ: the harder you push the bands, the more it saturates, gently. HEAT sets that colour without changing the level.",
   'TAB:td', "Presets: %s." % PD]),
  ('8. RMeq4 Rack', ['IMG:rmeq4rack_face.png|RMeq4 Rack, default settings.',
   "Very clean 6-band EQ with an Air Band for silky highs. The value under each band is the actual gain.",
   'TAB:t4', "No factory presets: save your own with the <b>+</b> button of the FX window.", 'PB']),
  ('9. RMGbuss Rack', ['IMG:rmgbussrack_face.png|RMGbuss Rack, default settings.',
   "VCA bus compressor to \"glue\" a mix or a drum bus. Starting point: ratio 4:1, ATTACK 10 or 30 ms, RELEASE Auto, then lower THRESHOLD until the meter shows 2 to 4 dB.",
   'TAB:tg', "Presets: %s." % PG]),
  ('10. RM9000JDYN Rack', ['IMG:rm9000jdynrack_face.png|RM9000JDYN Rack, default settings.',
   "Dynamics section of a console channel: compressor / limiter on the left, gate / expander on the right. Same size as RM9000JEQ Rack, so both panels line up. "
   "The <b>COMP</b> and <b>GATE / EXP</b> strips are buttons: click one to bypass its section.", 'TAB:tj',
   "No factory presets: save your own with the <b>+</b> button of the FX window."]),
  ('11. Common controls', [
   "BUL:<b>CALIB</b> (−12 to +12 dB): input trim compensated at the output. It changes how hard the circuit works, not the volume. Calibration: 0 VU = +4 dBu = −18 dBFS.",
   "BUL:<b>OUT</b> (−12 to +12 dB, on the EQs and RM9000JDYN Rack): clean output volume.",
   "BUL:<b>HQ</b> (on the EQs): ×2 oversampling, with 46 samples of latency compensated by REAPER. Off by default: zero latency.",
   "BUL:An invisible safety clipper cuts at 0 dBFS at the output.",
  ]),
  ('12. FAQ', [
   "QA:Which version should I choose?|The sound is the same. Use the rack version for the bottom docker, the vertical one for a tall window or a side docker.",
   "QA:The text is too small.|Increase the docker height, or open the plug-in in a floating window and drag its corner.",
   "API, SSL, Chandler and Maag are trademarks of their respective owners, with whom ReNo Mellow is not affiliated; the names only describe the units that inspired the plug-ins.",
  ]),
 ],
 ui=[('Drag up / down', '', 'Turn a knob. Hold <b>Shift</b> for fine adjustment.'),
     ('Ctrl-click', 'Cmd-click on Mac', 'Default value (except the stepped frequencies of RM550b Rack and RMdevilQ Rack).'),
     ('Double-click', 'a knob', 'Keyboard entry: type the value, <b>Enter</b> confirms, <b>Esc</b> cancels. Comma or dot.'),
     ('Click', 'button or switch', 'Toggles the setting. On RMGbuss Rack, clicking a mark on the scale selects it.'),
     ('Double-click', 'the name', 'Green or orange accent (RM9000JEQ, RM9000JDYN, RMeq4: on "RM"; RMGbuss: on the name).')],
 t5=[('Gain (grey skirt)', '0, ±2, 4, 6, 9, 12 dB', 'Band gain, stepped.'),
     ('LF', '30 to 400 Hz', 'Bell or shelf (switch on the left of the band).'),
     ('LMF', '75 Hz to 1 kHz', 'Bell.'), ('HMF', '800 Hz to 12.5 kHz', 'Bell.'),
     ('HF', '2.5 to 20 kHz', 'Bell or shelf (switch on the left of the band).'),
     ('IN', 'on / off (def. on)', 'Engages the EQ; the colour stays active.'),
     ('COLOR', 'on / off (def. on)', 'Character of the discrete amp and output transformer.')],
 t9=[('HPF', 'OUT, 20 to 600 Hz (×3)', 'Low cut, 18 dB/oct.'), ('LPF', 'OUT, 30 to 3 kHz (/3)', 'High cut, 12 dB/oct.'),
     ('LF', '40 to 600 Hz, ±15 dB', 'Shelf, or bell when SHELF is off.'),
     ('LMF', '200 Hz to 2.5 kHz (/3), ±20 dB', 'Mid band with adjustable Q (0.7 to 2.5).'), ('HMF', '600 Hz to 7 kHz (×3), ±20 dB', 'Mid band with adjustable Q (0.7 to 2.5).'),
     ('HF', '1.5 to 22 kHz, ±15 dB', 'Shelf, or bell when SHELF is off.'),
     ('VINTAGE', 'on / off', 'Sharper curves, resonant filters, coloured output stage.'),
     ('EQ BYPASS', 'on / off', 'Bypasses the 4 bands; the filters stay active.')],
 td=[('LOW CUT', '47, 82 or 150 Hz', 'Low cut, 18 dB/oct; both keys together = 150 Hz.'),
     ('BASS', '60 or 110 Hz, ±18 dB', 'Low shelf.'), ('LO MID', 'OUT, 220 to 820 Hz', 'Inductor mid band, sharp or wide Q.'),
     ('HI MID', 'OUT, 1.2 to 8.2 kHz', 'Inductor mid band, sharp or wide Q.'), ('TREBLE', '12 kHz, ±18 dB', 'High shelf.'),
     ('Scale −6 to +6', '1 step = 3 dB', 'Gain of every band. In wide Q, the mids act less.'),
     ('HEAT', '0 to 10 (def. 5)', 'Amount of colour; 5 = the hardware unit.'), ('BYPASS', 'switch', 'Bypasses the whole circuit.')],
 t4=[('SUB, 40, 160, 650 Hz', '−5 to +5', 'Fixed bells: wide in boost, tighter in cut.'), ('2.5 kHz', '−5 to +5', 'Fixed shelf.'),
     ('AIR BAND', 'OFF, 2.5 to 40 kHz', 'Frequency of the air shelf.'), ('AIR GAIN', '0 to 10', 'Amount of air (boost only).'),
     ('SIGNAL / PEAK', 'lights', 'Signal present (−20 dBu) / output peak (+21 dBu).'), ('IN/OUT', 'on / off (def. on)', 'Engages the EQ.')],
 tj=[('THRESH (comp)', '+10 to −20 dB', 'Threshold; the automatic make-up gain is shown in brackets.'), ('RATIO', 'OFF, then up to inf:1', 'Compression ratio.'),
     ('RELEASE', '0.1 to 4 s', 'Release (one for the compressor, one for the gate).'), ('PK', 'on / off', 'Peak detection with hard knee; off: RMS with soft knee.'),
     ('FAST ATTK', 'on / off', 'Fast attack (one per section).'), ('THRESH (gate)', '−30 to +10 dB', 'Gate opening threshold.'),
     ('RANGE', 'OFF to 40 dB', 'Maximum attenuation; at 0 the gate does nothing.'), ('HOLD', '0 to 300 ms', 'Hold time before closing.'),
     ('EXP', 'on / off', '2:1 expander instead of the gate.'), ('IN / LINK / ANALOG', 'on / off', 'Engage / linked channels / analogue colour.'),
     ('GR / INPUT', 'LEDs', 'Gate (green) and compressor (yellow, red) reduction / input level.')],
 tg=[('THRESHOLD', '−15 to +15 dB', 'Threshold.'), ('ATTACK', '0.1 to 30 ms (6 steps)', 'Attack time.'), ('RATIO', '2:1, 4:1, 10:1', 'Compression ratio.'),
     ('RELEASE', '0.1 to 1.2 s, Auto', 'Release time.'), ('MAKE-UP', '−5 to +15 dB', 'Gain after compression.'),
     ('SC FILTER', 'OFF to 500 Hz', 'Low cut on the detection only.'), ('MIX', '0 to 100 %', 'Parallel compression.'),
     ('IN / ANALOG / MODERN', 'on / off', 'Engage / input transformer / output EQ −2 dB at 400 Hz.')],
)
TM['RMRack'] = ('', '')
if __name__ == '__main__':
    for lang in ('FR', 'EN'): print(build(R, lang))
