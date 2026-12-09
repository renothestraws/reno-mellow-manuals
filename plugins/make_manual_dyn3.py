# Manuels RM1982comp, RM1982De-ess, RM1982debleed (FR / EN) - mise en page et textes communs de make_manual_dyn.py
# python3 make_manual_dyn3.py (dans plugins/) -> RM1982comp/, RM1982De-ess/, RM1982debleed/
from make_manual_dyn import install_fr, install_en, KB, TM, build
from make_manual_dyn2 import presets_fr, presets_en

SC_FR = ("<b>Side-chain externe</b> : le signal de détection arrive sur les entrées <b>3/4</b> de la piste. Dans REAPER, mettez la piste en "
         "4 canaux et créez un envoi (send) de la piste de détection vers les canaux 3/4 de cette piste, puis allumez le bouton EXT du plug-in.")
SC_EN = ("<b>External side-chain</b>: the detection signal comes in on track inputs <b>3/4</b>. In REAPER, set the track to 4 channels and "
         "create a send from the key track to channels 3/4 of this track, then turn on the plug-in's EXT button.")
NOPRE_FR = "Pas de presets d'usine : utilisez le bouton <b>+</b> (Presets) de la fenêtre d'effet de REAPER. Tous les réglages sont automatisables."
NOPRE_EN = "No factory presets: use the <b>+</b> (Presets) button of the REAPER FX window. Every setting can be automated."

# ---------------------------------------------------------------- RM1982comp
PCOMP = "<b>All Around</b>, <b>Kick Control</b>, <b>Snare Control</b>, <b>In Your face</b>, <b>Low Rider</b>, <b>Vocals Clean Rider</b>"
COMP = dict(name='RM1982comp', img='rm1982comp_face.png', version='1.10')
COMP['FR'] = dict(
 sub="Compresseur polyvalent et transparent de la série 1982",
 cap="La façade de RM1982comp (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RM1982comp</b> est le compresseur « à tout faire » de la série 1982 : transparent, sans couleur, avec tous les réglages d'un "
   "compresseur moderne. Il convient aussi bien pour tenir une voix que pour contrôler une grosse caisse, coller un bus ou faire de la "
   "compression parallèle grâce à MIX.",
   "IMAGE",
   "À droite, la <b>courbe de transfert</b> (entrée en bas, sortie à gauche) montre le seuil, le ratio et le genou, avec le mode FF ou FB. "
   "Le mètre <b>GR</b> affiche la réduction de gain jusqu'à 24 dB, avec la valeur en cours et le maximum récent (« max »).",
   "<b>Chaîne du signal</b> : entrée → détection (entrée en FF, sortie du VCA en FB, ou entrées 3/4 avec EXT SC ; filtre SC HPF ; fenêtre "
   "RMS) → VCA (THRESHOLD, RATIO, KNEE, ATTACK, RELEASE) → MAKE-UP → MIX avec le signal sec. Les deux canaux sont liés (le plus fort commande). "
   "<b>Latence nulle</b>, donc pas d'effet de filtre en peigne avec MIX. Pas d'écrêteur interne.",
  ]),
  ('2. Installation', install_fr('RM1982comp') + [presets_fr(PCOMP)]),
  ('3. Réglages', ['TABLE']),
  ('4. Courbes d\'attaque et de relâchement', [
   "Sous ATTACK et RELEASE, trois boutons choisissent la <b>forme du mouvement</b> du gain. Les temps affichés sont ceux de la courbe "
   "FAST ; les deux autres atteignent 90 % du mouvement au même instant.",
   "BUL:<b>FAST</b> (défaut) : départ rapide et fin lente, le comportement classique d'un compresseur analogique.",
   "BUL:<b>SLOW</b> : départ lent et fin rapide : laisse passer plus d'attaque (attaque) ou garde la compression plus longtemps avant de "
   "relâcher (relâchement).",
   "BUL:<b>LIN</b> : mouvement linéaire, entre les deux.",
   "<b>AUTO REL</b> : le relâchement s'allonge (jusqu'à 4 fois) quand la compression dure, et reste court sur les transitoires isolés. "
   "Pratique sur un bus ou une voix au niveau changeant.",
  ]),
  ('5. Side-chain', [
   "BUL:<b>SC HPF</b> retire le grave de la détection seulement (12 dB/oct) : la basse ou la grosse caisse ne font plus pomper tout le mix.",
   "BUL:<b>RMS</b> : 0 ms = détection crête (réagit à chaque transitoire) ; plus la fenêtre est longue, plus la compression suit le niveau "
   "moyen et devient douce.",
   "BUL:" + SC_FR,
  ]),
  ('6. Souris et clavier', None),
  ('7. Bien démarrer', [
   "<b>1.</b> Choisissez le ratio. <b>2.</b> Baissez <b>THRESHOLD</b> jusqu'à voir la réduction voulue sur le mètre GR. <b>3.</b> Réglez "
   "ATTACK (plus long = plus d'attaque conservée) et RELEASE (en rythme avec le morceau). <b>4.</b> Compensez avec <b>MAKE-UP</b>.",
   "Points de départ (à ajuster à l'oreille) ; les presets d'usine en donnent d'autres :",
   "BUL:<b>Voix</b> : FF, 3:1 à 4:1, ATTACK 5 à 10 ms, RELEASE 100 à 200 ms ou AUTO REL, RMS 10 à 30 ms.",
   "BUL:<b>Grosse caisse, caisse claire</b> : 4:1 à 6:1, ATTACK 10 à 30 ms pour garder le claquement, RELEASE court, RMS 0.",
   "BUL:<b>Bus</b> : FB, 2:1, KNEE 6 à 12 dB, ATTACK 10 à 30 ms, AUTO REL, SC HPF vers 100 Hz, 1 à 3 dB de réduction.",
   "BUL:<b>Compression parallèle</b> : ratio élevé, beaucoup de réduction, puis MIX entre 30 et 60 %.",
  ]),
  ('8. Questions fréquentes', [
   "QA:FF ou FB ?|FF (feedforward) mesure l'entrée : précis et prévisible. FB (feedback) mesure la sortie du VCA, avant le make-up : la "
   "compression est plus ronde, avec un genou plus progressif, et devient plus vive quand le ratio monte. Le seuil et le ratio gardent le "
   "même sens dans les deux modes.",
   "QA:MAKE-UP change-t-il la compression ?|Non, même en FB : la détection se fait avant le make-up.",
   "QA:Pourquoi pas d'écrêteur de sécurité ?|C'est un choix : RM1982comp reste totalement transparent. Surveillez votre niveau de sortie, "
   "ou ajoutez RM1982clip après lui.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('THRESHOLD', '−60 à 0 dB (déf. −18)', 'Seuil de compression.'),
  ('RATIO', '1:1 à 20:1 (déf. 4:1)', 'Quantité de compression au-dessus du seuil.'),
  ('KNEE', '0 à 18 dB (déf. 6)', 'Genou : 0 = dur (HARD), 18 dB = très doux.'),
  ('ATTACK', '0,1 à 50 ms (déf. 10)', 'Vitesse de prise de la compression, avec 3 courbes (§ 4).'),
  ('RELEASE', '25 ms à 3 s (déf. 150 ms)', 'Vitesse de relâchement, avec 3 courbes (§ 4). Le potard est plus précis entre 25 et 300 ms.'),
  ('MODE FF / FB', 'boutons', 'Détection sur l\'entrée (feedforward) ou sur la sortie du VCA (feedback).'),
  ('EXT SC', 'on / off', 'Détection sur les entrées 3/4 (§ 5).'),
  ('AUTO REL', 'on / off', 'Relâchement automatique selon le programme (§ 4).'),
  ('RMS', '0 à 500 ms (déf. 10)', 'Fenêtre de détection : 0 = crête (PEAK), au-delà = RMS glissant.'),
  ('SC HPF', 'OFF à 500 Hz (déf. OFF)', 'Coupe-bas sur la détection, 12 dB/oct ; potard plus précis jusqu\'à 200 Hz.'),
  ('MAKE-UP', '−12 à +24 dB (déf. 0)', 'Gain de sortie après compression.'),
  ('MIX', '0 à 100 % (déf. 100)', 'Mélange sec (DRY) / compressé (WET) : compression parallèle sans quitter le plug-in.'),
 ],
)
COMP['EN'] = dict(
 sub="Versatile, transparent compressor from the 1982 series",
 cap="The RM1982comp panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RM1982comp</b> is the all-purpose compressor of the 1982 series: transparent, colourless, with every control of a modern "
   "compressor. It is just as good at holding a vocal as at controlling a kick, gluing a bus or doing parallel compression thanks to MIX.",
   "IMAGE",
   "On the right, the <b>transfer curve</b> (input along the bottom, output on the left) shows threshold, ratio and knee, along with the FF "
   "or FB mode. The <b>GR</b> meter shows gain reduction down to 24 dB, with the current value and the recent maximum (\"max\").",
   "<b>Signal flow</b>: input → detection (input in FF, VCA output in FB, or inputs 3/4 with EXT SC; SC HPF filter; RMS window) → VCA "
   "(THRESHOLD, RATIO, KNEE, ATTACK, RELEASE) → MAKE-UP → MIX with the dry signal. Both channels are linked (the louder one drives). "
   "<b>Zero latency</b>, so no comb filtering with MIX. No internal clipper.",
  ]),
  ('2. Installation', install_en('RM1982comp') + [presets_en(PCOMP)]),
  ('3. Controls', ['TABLE']),
  ('4. Attack and release curves', [
   "Below ATTACK and RELEASE, three buttons choose the <b>shape of the gain movement</b>. The displayed times are those of the FAST curve; "
   "the other two reach 90 % of the movement at the same moment.",
   "BUL:<b>FAST</b> (default): fast start and slow end, the classic behaviour of an analogue compressor.",
   "BUL:<b>SLOW</b>: slow start and fast end: lets more attack through (attack) or holds the compression longer before releasing (release).",
   "BUL:<b>LIN</b>: linear movement, in between.",
   "<b>AUTO REL</b>: the release gets longer (up to 4 times) when compression lasts, and stays short on isolated transients. Handy on a bus "
   "or a vocal with a changing level.",
  ]),
  ('5. Side-chain', [
   "BUL:<b>SC HPF</b> removes low end from the detection only (12 dB/oct): bass or kick no longer make the whole mix pump.",
   "BUL:<b>RMS</b>: 0 ms = peak detection (reacts to every transient); the longer the window, the more compression follows the average "
   "level and the softer it gets.",
   "BUL:" + SC_EN,
  ]),
  ('6. Mouse and keyboard', None),
  ('7. Getting started', [
   "<b>1.</b> Choose the ratio. <b>2.</b> Lower <b>THRESHOLD</b> until the GR meter shows the reduction you want. <b>3.</b> Set ATTACK "
   "(longer = more attack kept) and RELEASE (in time with the song). <b>4.</b> Make up with <b>MAKE-UP</b>.",
   "Starting points (adjust by ear); the factory presets give others:",
   "BUL:<b>Vocals</b>: FF, 3:1 to 4:1, ATTACK 5 to 10 ms, RELEASE 100 to 200 ms or AUTO REL, RMS 10 to 30 ms.",
   "BUL:<b>Kick, snare</b>: 4:1 to 6:1, ATTACK 10 to 30 ms to keep the snap, short RELEASE, RMS 0.",
   "BUL:<b>Bus</b>: FB, 2:1, KNEE 6 to 12 dB, ATTACK 10 to 30 ms, AUTO REL, SC HPF around 100 Hz, 1 to 3 dB of reduction.",
   "BUL:<b>Parallel compression</b>: high ratio, lots of reduction, then MIX between 30 and 60 %.",
  ]),
  ('8. FAQ', [
   "QA:FF or FB?|FF (feedforward) measures the input: precise and predictable. FB (feedback) measures the VCA output, before make-up: "
   "compression is rounder, with a more gradual knee, and gets livelier as the ratio rises. Threshold and ratio keep the same meaning in "
   "both modes.",
   "QA:Does MAKE-UP change the compression?|No, not even in FB: detection happens before make-up.",
   "QA:Why no safety clipper?|By design: RM1982comp stays fully transparent. Watch your output level, or add RM1982clip after it.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('THRESHOLD', '−60 to 0 dB (def. −18)', 'Compression threshold.'),
  ('RATIO', '1:1 to 20:1 (def. 4:1)', 'Amount of compression above the threshold.'),
  ('KNEE', '0 to 18 dB (def. 6)', 'Knee: 0 = hard (HARD), 18 dB = very soft.'),
  ('ATTACK', '0.1 to 50 ms (def. 10)', 'How fast compression engages, with 3 curves (§ 4).'),
  ('RELEASE', '25 ms to 3 s (def. 150 ms)', 'How fast it releases, with 3 curves (§ 4). The knob is finer between 25 and 300 ms.'),
  ('MODE FF / FB', 'buttons', 'Detection on the input (feedforward) or on the VCA output (feedback).'),
  ('EXT SC', 'on / off', 'Detection on inputs 3/4 (§ 5).'),
  ('AUTO REL', 'on / off', 'Programme-dependent automatic release (§ 4).'),
  ('RMS', '0 to 500 ms (def. 10)', 'Detection window: 0 = peak (PEAK), above = sliding RMS.'),
  ('SC HPF', 'OFF to 500 Hz (def. OFF)', 'Low cut on the detection, 12 dB/oct; the knob is finer up to 200 Hz.'),
  ('MAKE-UP', '−12 to +24 dB (def. 0)', 'Output gain after compression.'),
  ('MIX', '0 to 100 % (def. 100)', 'Dry (DRY) / compressed (WET) blend: parallel compression without leaving the plug-in.'),
 ],
)

# ---------------------------------------------------------------- RM1982De-ess
DESS = dict(name='RM1982De-ess', img='rm1982de-ess_face.png', version='1.7')
DESS['FR'] = dict(
 sub="De-esser de la série 1982",
 cap="La façade de RM1982De-ess (rendu par le code du plug-in, couleur verte, réglages par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RM1982De-ess</b> atténue les sifflantes (« s », « ch », « t ») d'une voix, et plus largement tout excès d'aigu passager : cymbales "
   "trop vives, guitare acoustique agressive, bus ou mix trop brillant. Il ne baisse le son que pendant la sifflante et laisse le reste intact.",
   "IMAGE",
   "L'écran du haut montre la <b>réduction de gain</b> (GR) qui défile pendant la lecture, avec sa valeur à droite.",
   "<b>Chaîne du signal</b> : détection (bande filtrée par HPF / LPF, sur le signal ou sur les entrées 3/4) → réduction de gain, sur tout le "
   "signal (WIDE) ou sur les aigus seulement (SPLIT) → OUTPUT → écrêteur de sécurité 0 dBFS.",
   "<b>Latence</b> : nulle en WIDE sans lookahead. SPLIT ajoute quelques échantillons, LOOKAHEAD ajoute sa durée ; REAPER compense les deux.",
  ]),
  ('2. Installation', install_fr('RM1982De-ess') + [NOPRE_FR]),
  ('3. Réglages', ['TABLE']),
  ('4. Les modes', [
   "BUL:<b>VOCAL</b> (défaut) : détection « intelligente » pour une voix seule. Le de-esser n'agit que si la bande aiguë <b>domine le reste "
   "du spectre</b> (vraie sifflante), pas quand la voix est simplement forte. Avec un seuil très bas, toutes les sifflantes sont réduites "
   "d'environ la valeur de RANGE.",
   "BUL:<b>ALLROUND</b> : la bande filtrée et le seuil suffisent. Pour un mix, une batterie, des cymbales : il se comporte comme un "
   "limiteur d'aigus.",
   "BUL:<b>WIDE</b> (défaut) : tout le signal baisse pendant la sifflante. Naturel et sans latence.",
   "BUL:<b>SPLIT</b> : seuls les aigus au-dessus du HPF baissent. La séparation des bandes est complémentaire : quand rien ne se passe, le "
   "signal ressort intact. Plus discret sur une voix pleine ou un mix.",
  ]),
  ('5. Stéréo, side-chain et écoute', [
   "BUL:<b>STEREO LINK</b> (0 à 100 %) : à 100 %, les deux canaux reçoivent la même réduction et l'image reste stable ; à 0, chaque canal est "
   "traité seul.",
   "BUL:Le bouton sous STEREO LINK passe de <b>STEREO</b> à <b>MID</b> puis <b>SIDE</b> : traitement de tout le signal, du centre seul "
   "(voix principale) ou des côtés seuls (chœurs, cymbales larges).",
   "BUL:<b>LOOKAHEAD</b> (0 à 15 ms) : le de-esser anticipe et attrape le début de la sifflante.",
   "BUL:<b>AUDITION SC</b> fait entendre la bande de détection : pratique pour régler HPF et LPF sur les « s ». <b>LISTEN</b> fait entendre ce "
   "qui est retiré : on doit n'entendre que des sifflantes.",
   "BUL:" + SC_FR.replace("le bouton EXT", "le bouton EXT 3/4"),
  ]),
  ('6. Souris et clavier', None),
  ('7. Bien démarrer', [
   "<b>1.</b> Allumez <b>AUDITION SC</b> et réglez <b>HPF</b> (et éventuellement LPF) pour n'entendre que les « s » ; éteignez AUDITION. "
   "<b>2.</b> Baissez <b>THRESHOLD</b> jusqu'à ce que la GR réagisse sur chaque sifflante. <b>3.</b> Limitez l'effet avec <b>RANGE</b> "
   "(3 à 6 dB suffisent souvent). <b>4.</b> Vérifiez avec <b>LISTEN</b> qu'on n'entend pas de voyelles dans ce qui est retiré.",
   "BUL:<b>Voix</b> : VOCAL, WIDE ou SPLIT, HPF 5 à 8 kHz, RANGE 4 à 8 dB.",
   "BUL:<b>Voix aiguë ou féminine</b> : HPF plus haut (7 à 10 kHz).",
   "BUL:<b>Cymbales, bus, mix</b> : ALLROUND, SPLIT, RANGE 2 à 4 dB, LOOKAHEAD 2 à 5 ms.",
  ]),
  ('8. Questions fréquentes', [
   "QA:La voix devient « zézayante ».|Trop de réduction : baissez RANGE ou remontez THRESHOLD, ou passez en SPLIT.",
   "QA:Le de-esser agit sur des voyelles fortes.|Restez en mode VOCAL, qui ignore une voix simplement forte, et remontez HPF.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('THRESHOLD', '−60 à 0 dB (déf. −20)', 'Niveau de détection au-dessus duquel le de-esser agit.'),
  ('RANGE', '0 à 24 dB (déf. 6)', 'Réduction maximale.'),
  ('HPF', '2 à 20 kHz (déf. 6 kHz)', 'Bas de la bande de détection (et fréquence de séparation en SPLIT).'),
  ('LPF', '2 à 20 kHz (déf. OFF)', 'Haut de la bande de détection ; 20 kHz = OFF.'),
  ('VOCAL / ALLROUND', 'boutons', 'Mode de détection (§ 4).'),
  ('WIDE / SPLIT', 'boutons', 'Réduction sur tout le signal ou sur les aigus seulement (§ 4).'),
  ('SIDE CHAIN IN / EXT 3/4', 'boutons', 'Détection sur le signal lui-même ou sur les entrées 3/4.'),
  ('STEREO LINK', '0 à 100 % (déf. 100)', 'Liaison des deux canaux ; bouton STEREO / MID / SIDE dessous (§ 5).'),
  ('LOOKAHEAD', '0 à 15 ms (déf. OFF)', 'Anticipation (latence compensée).'),
  ('OUTPUT', '−12 à +12 dB (déf. 0)', 'Gain de sortie.'),
  ('AUDITION SC / LISTEN', 'on / off', 'Écoute de la bande de détection / du signal retiré (§ 5).'),
 ],
)
DESS['EN'] = dict(
 sub="De-esser from the 1982 series",
 cap="The RM1982De-ess panel (rendered from the plug-in code, green colour, default settings, no signal).",
 S=[
  ('1. Overview', [
   "<b>RM1982De-ess</b> tames the sibilants (\"s\", \"sh\", \"t\") of a vocal, and more generally any passing excess of highs: harsh "
   "cymbals, aggressive acoustic guitar, an over-bright bus or mix. It only turns the sound down during the sibilant and leaves the rest untouched.",
   "IMAGE",
   "The top display shows the scrolling <b>gain reduction</b> (GR) during playback, with its value on the right.",
   "<b>Signal flow</b>: detection (band filtered by HPF / LPF, on the signal or on inputs 3/4) → gain reduction, on the whole signal (WIDE) "
   "or on the highs only (SPLIT) → OUTPUT → 0 dBFS safety clipper.",
   "<b>Latency</b>: zero in WIDE without lookahead. SPLIT adds a few samples, LOOKAHEAD adds its own duration; REAPER compensates both.",
  ]),
  ('2. Installation', install_en('RM1982De-ess') + [NOPRE_EN]),
  ('3. Controls', ['TABLE']),
  ('4. Modes', [
   "BUL:<b>VOCAL</b> (default): \"smart\" detection for a solo voice. The de-esser only acts when the high band <b>dominates the rest of "
   "the spectrum</b> (true sibilance), not when the voice is simply loud. With a very low threshold, every sibilant is reduced by about "
   "the RANGE value.",
   "BUL:<b>ALLROUND</b>: the filtered band and the threshold are enough. For a mix, drums, cymbals: it behaves like a high-frequency limiter.",
   "BUL:<b>WIDE</b> (default): the whole signal is turned down during the sibilant. Natural and latency-free.",
   "BUL:<b>SPLIT</b>: only the highs above the HPF are turned down. The band split is complementary: when nothing happens, the signal "
   "comes out untouched. More discreet on a full vocal or a mix.",
  ]),
  ('5. Stereo, side-chain and monitoring', [
   "BUL:<b>STEREO LINK</b> (0 to 100 %): at 100 %, both channels get the same reduction and the image stays stable; at 0, each channel is "
   "processed on its own.",
   "BUL:The button below STEREO LINK steps from <b>STEREO</b> to <b>MID</b> to <b>SIDE</b>: processing of the whole signal, the centre only "
   "(lead vocal) or the sides only (backing vocals, wide cymbals).",
   "BUL:<b>LOOKAHEAD</b> (0 to 15 ms): the de-esser anticipates and catches the start of the sibilant.",
   "BUL:<b>AUDITION SC</b> lets you hear the detection band: handy to set HPF and LPF on the \"s\". <b>LISTEN</b> lets you hear what is "
   "removed: you should only hear sibilants.",
   "BUL:" + SC_EN.replace("EXT button", "EXT 3/4 button"),
  ]),
  ('6. Mouse and keyboard', None),
  ('7. Getting started', [
   "<b>1.</b> Turn on <b>AUDITION SC</b> and set <b>HPF</b> (and LPF if needed) so you only hear the \"s\"; turn AUDITION off. <b>2.</b> Lower "
   "<b>THRESHOLD</b> until GR reacts on each sibilant. <b>3.</b> Limit the effect with <b>RANGE</b> (3 to 6 dB is often enough). <b>4.</b> "
   "Check with <b>LISTEN</b> that no vowels can be heard in what is removed.",
   "BUL:<b>Vocals</b>: VOCAL, WIDE or SPLIT, HPF 5 to 8 kHz, RANGE 4 to 8 dB.",
   "BUL:<b>High or female voice</b>: higher HPF (7 to 10 kHz).",
   "BUL:<b>Cymbals, bus, mix</b>: ALLROUND, SPLIT, RANGE 2 to 4 dB, LOOKAHEAD 2 to 5 ms.",
  ]),
  ('8. FAQ', [
   "QA:The voice starts to lisp.|Too much reduction: lower RANGE or raise THRESHOLD, or switch to SPLIT.",
   "QA:The de-esser acts on loud vowels.|Stay in VOCAL mode, which ignores a voice that is simply loud, and raise HPF.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('THRESHOLD', '−60 to 0 dB (def. −20)', 'Detection level above which the de-esser acts.'),
  ('RANGE', '0 to 24 dB (def. 6)', 'Maximum reduction.'),
  ('HPF', '2 to 20 kHz (def. 6 kHz)', 'Bottom of the detection band (and split frequency in SPLIT).'),
  ('LPF', '2 to 20 kHz (def. OFF)', 'Top of the detection band; 20 kHz = OFF.'),
  ('VOCAL / ALLROUND', 'buttons', 'Detection mode (§ 4).'),
  ('WIDE / SPLIT', 'buttons', 'Reduction on the whole signal or on the highs only (§ 4).'),
  ('SIDE CHAIN IN / EXT 3/4', 'buttons', 'Detection on the signal itself or on inputs 3/4.'),
  ('STEREO LINK', '0 to 100 % (def. 100)', 'Channel link; STEREO / MID / SIDE button below (§ 5).'),
  ('LOOKAHEAD', '0 to 15 ms (def. OFF)', 'Look-ahead (latency compensated).'),
  ('OUTPUT', '−12 to +12 dB (def. 0)', 'Output gain.'),
  ('AUDITION SC / LISTEN', 'on / off', 'Monitor the detection band / the removed signal (§ 5).'),
 ],
)

# ---------------------------------------------------------------- RM1982debleed
PDB = "<b>Kick Magic</b>, <b>Snare My Clean</b>, <b>Tom</b>, <b>Live Vocal</b>, <b>Buzzy Bass</b>, <b>Room Sidechain from Snare</b>"
DB = dict(name='RM1982debleed', img='rm1982debleed_face.png', version='1.8')
DB['FR'] = dict(
 sub="Réducteur de repisse (gate / expandeur au-dessus d'un crossover) de la série 1982",
 cap="La façade de RM1982debleed (rendu par le code du plug-in, couleur verte, réglages par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RM1982debleed</b> réduit la <b>repisse</b> (les autres instruments captés par un micro) sans couper le corps du son. C'est une porte "
   "de bruit (gate) ou un expandeur qui n'agit <b>qu'au-dessus d'une fréquence de séparation</b> réglable (XOVER) : tout ce qui est sous "
   "le crossover passe intact. Sur un micro de caisse claire, par exemple, la charleston et les cymbales disparaissent entre les coups, "
   "mais le grave et la résonance de la caisse restent naturels.",
   "IMAGE",
   "L'écran montre le niveau d'entrée (gris), de sortie (cyan) et la réduction (ambre), avec les seuils <b>OPEN</b> et <b>CLOSE</b> en "
   "pointillés, et la courbe de transfert en petit. La LED <b>OPEN</b> sous le seuil s'allume quand la porte est ouverte.",
   "<b>Séparation des bandes</b> : complémentaire, à phase quasi linéaire. Porte ouverte, le signal ressort identique, sans déphasage. "
   "Coût : une <b>latence fixe d'environ 1,7 ms</b>, plus le LOOKAHEAD éventuel ; REAPER les compense automatiquement.",
  ]),
  ('2. Installation', install_fr('RM1982debleed') + [presets_fr(PDB)]),
  ('3. Réglages', ['TABLE']),
  ('4. Seuil, CLOSE et ratio', [
   "BUL:La porte s'ouvre quand le signal dépasse <b>THRESHOLD</b> et se referme quand il passe sous THRESHOLD moins <b>CLOSE</b>. "
   "Exemple : −40 dBFS et 6 dB de CLOSE, la porte se ferme à −46 dBFS. Cet écart (hystérésis) évite que la porte « batte » sur les sons qui "
   "tiennent autour du seuil.",
   "BUL:<b>RATIO</b> règle l'expansion sous le seuil : à 4:1, chaque dB sous le seuil devient 4 dB plus bas. Vers 5:1 et au-delà, on se "
   "rapproche d'une porte ; <b>inf</b> = porte franche. Un ratio de 2:1 à 3:1 donne une réduction douce et naturelle.",
   "BUL:<b>RANGE</b> fixe le plancher : avec 12 dB, la repisse est baissée de 12 dB au maximum, jamais coupée. Plus naturel que 100 dB sur "
   "les micros de batterie.",
  ]),
  ('5. Side-chain', [
   "BUL:<b>SC HPF</b> (OFF à 2 kHz) et <b>SC LPF</b> (500 Hz à OFF) filtrent seulement la détection : on vise la fréquence de l'instrument "
   "pour que la porte ne s'ouvre pas sur la repisse (par exemple SC LPF bas sur une grosse caisse pour ignorer les cymbales).",
   "BUL:<b>AUDITION</b> fait entendre le signal de détection filtré.",
   "BUL:" + SC_FR.replace("le bouton EXT", "le bouton EXT 3/4") + " Exemple : ouvrir un micro de salle au rythme de la caisse claire "
   "(preset <b>Room Sidechain from Snare</b>).",
  ]),
  ('6. Souris et clavier', None),
  ('7. Bien démarrer', [
   "<b>1.</b> Partez d'un preset proche (Kick Magic, Snare My Clean, Tom…). <b>2.</b> Réglez <b>XOVER</b> : assez bas pour inclure la "
   "repisse gênante, assez haut pour garder le corps de l'instrument. <b>3.</b> Réglez <b>THRESHOLD</b> pour que la LED OPEN s'allume sur "
   "chaque coup et pas sur la repisse. <b>4.</b> Ajustez <b>HOLD</b> et <b>RELEASE</b> pour garder la queue naturelle du son, puis "
   "<b>RANGE</b> pour doser la réduction.",
   "BUL:<b>Caisse claire</b> : XOVER 1 à 2 kHz, ATTACK très court, HOLD 20 à 50 ms, RELEASE 100 à 200 ms.",
   "BUL:<b>Toms</b> : XOVER 500 Hz à 1 kHz, HOLD et RELEASE plus longs pour garder la résonance.",
   "BUL:<b>Voix en live</b> : XOVER 1 à 3 kHz, RATIO 2:1 à 3:1, RANGE 6 à 12 dB : la repisse de batterie dans le micro voix baisse entre "
   "les phrases sans couper la voix.",
  ]),
  ('8. Questions fréquentes', [
   "QA:Quelle différence avec RM1982Gate ?|RM1982Gate agit sur tout le spectre. RM1982debleed n'agit qu'au-dessus du XOVER : le grave "
   "reste ouvert, ce qui évite l'effet de « trou » quand la porte se ferme.",
   "QA:Le début des coups est mangé.|Raccourcissez ATTACK ou ajoutez 1 à 3 ms de LOOKAHEAD.",
   "QA:La porte s'ouvre et se ferme en rafale.|Augmentez CLOSE (hystérésis) ou HOLD.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('THRESHOLD', '−80 à 0 dBFS (déf. −40)', 'Niveau d\'ouverture.'),
  ('CLOSE', '0 à 24 dB (déf. 3)', 'Hystérésis : écart entre le seuil d\'ouverture et le seuil de fermeture.'),
  ('RATIO', '1:1 à inf (déf. 10:1)', 'Quantité d\'expansion sous le seuil ; inf = porte franche.'),
  ('RANGE', '0 à 100 dB (déf. 40)', 'Réduction maximale (plancher).'),
  ('KNEE', '0 à 30 dB (déf. 6)', 'Coude doux sous le seuil.'),
  ('LOOKAHEAD', '0 à 10 ms (déf. OFF)', 'Pré-ouverture ; ajoute exactement cette latence (compensée).'),
  ('ATTACK', '0,01 à 250 ms (déf. 0,5)', 'Vitesse d\'ouverture.'),
  ('HOLD', '0 à 250 ms (déf. 20)', 'Durée minimale d\'ouverture complète.'),
  ('RELEASE', '5 ms à 5 s (déf. 120 ms)', 'Vitesse de fermeture.'),
  ('XOVER', '200 Hz à 5 kHz (déf. 1 kHz)', 'Fréquence de séparation : la porte agit seulement au-dessus.'),
  ('OUTPUT', '−20 à +20 dB (déf. 0)', 'Gain de sortie.'),
  ('SIDE CHAIN EXT 3/4', 'on / off', 'Détection sur les entrées 3/4 (§ 5).'),
  ('SC HPF / SC LPF', 'OFF – 2 kHz / 500 Hz – OFF', 'Filtres sur la détection seulement.'),
  ('AUDITION', 'on / off', 'Écoute du signal de détection filtré.'),
 ],
)
DB['EN'] = dict(
 sub="De-bleeder (gate / expander above a crossover) from the 1982 series",
 cap="The RM1982debleed panel (rendered from the plug-in code, green colour, default settings, no signal).",
 S=[
  ('1. Overview', [
   "<b>RM1982debleed</b> reduces <b>bleed</b> (other instruments picked up by a mic) without cutting the body of the sound. It is a gate or "
   "expander that only acts <b>above an adjustable crossover frequency</b> (XOVER): everything below the crossover passes untouched. On a "
   "snare mic, for example, hi-hat and cymbals disappear between hits, but the drum's low end and resonance stay natural.",
   "IMAGE",
   "The display shows input level (grey), output (cyan) and reduction (amber), with the <b>OPEN</b> and <b>CLOSE</b> thresholds as dashed "
   "lines, and a small transfer curve. The <b>OPEN</b> LED below the threshold lights when the gate is open.",
   "<b>Band split</b>: complementary, near-linear phase. With the gate open, the signal comes out identical, with no phase shift. Cost: a "
   "<b>fixed latency of about 1.7 ms</b>, plus any LOOKAHEAD; REAPER compensates them automatically.",
  ]),
  ('2. Installation', install_en('RM1982debleed') + [presets_en(PDB)]),
  ('3. Controls', ['TABLE']),
  ('4. Threshold, CLOSE and ratio', [
   "BUL:The gate opens when the signal goes above <b>THRESHOLD</b> and closes when it falls below THRESHOLD minus <b>CLOSE</b>. Example: "
   "−40 dBFS and 6 dB of CLOSE, the gate closes at −46 dBFS. This gap (hysteresis) stops the gate from chattering on sounds hovering "
   "around the threshold.",
   "BUL:<b>RATIO</b> sets the expansion below the threshold: at 4:1, each dB below the threshold becomes 4 dB lower. Around 5:1 and above, it "
   "gets close to a gate; <b>inf</b> = hard gate. A ratio of 2:1 to 3:1 gives a soft, natural reduction.",
   "BUL:<b>RANGE</b> sets the floor: with 12 dB, bleed is lowered by 12 dB at most, never cut. More natural than 100 dB on drum mics.",
  ]),
  ('5. Side-chain', [
   "BUL:<b>SC HPF</b> (OFF to 2 kHz) and <b>SC LPF</b> (500 Hz to OFF) filter the detection only: aim at the instrument's frequency so the "
   "gate does not open on bleed (for example a low SC LPF on a kick to ignore cymbals).",
   "BUL:<b>AUDITION</b> lets you hear the filtered detection signal.",
   "BUL:" + SC_EN.replace("EXT button", "EXT 3/4 button") + " Example: open a room mic in time with the snare (preset "
   "<b>Room Sidechain from Snare</b>).",
  ]),
  ('6. Mouse and keyboard', None),
  ('7. Getting started', [
   "<b>1.</b> Start from a close preset (Kick Magic, Snare My Clean, Tom…). <b>2.</b> Set <b>XOVER</b>: low enough to include the "
   "annoying bleed, high enough to keep the instrument's body. <b>3.</b> Set <b>THRESHOLD</b> so the OPEN LED lights on every hit and not on "
   "the bleed. <b>4.</b> Adjust <b>HOLD</b> and <b>RELEASE</b> to keep the sound's natural tail, then <b>RANGE</b> to dose the reduction.",
   "BUL:<b>Snare</b>: XOVER 1 to 2 kHz, very short ATTACK, HOLD 20 to 50 ms, RELEASE 100 to 200 ms.",
   "BUL:<b>Toms</b>: XOVER 500 Hz to 1 kHz, longer HOLD and RELEASE to keep the resonance.",
   "BUL:<b>Live vocals</b>: XOVER 1 to 3 kHz, RATIO 2:1 to 3:1, RANGE 6 to 12 dB: drum bleed in the vocal mic drops between phrases "
   "without cutting the voice.",
  ]),
  ('8. FAQ', [
   "QA:What is the difference with RM1982Gate?|RM1982Gate acts on the whole spectrum. RM1982debleed only acts above XOVER: the low end stays "
   "open, which avoids the \"hole\" effect when the gate closes.",
   "QA:The start of the hits gets eaten.|Shorten ATTACK or add 1 to 3 ms of LOOKAHEAD.",
   "QA:The gate opens and closes in bursts.|Increase CLOSE (hysteresis) or HOLD.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('THRESHOLD', '−80 to 0 dBFS (def. −40)', 'Opening level.'),
  ('CLOSE', '0 to 24 dB (def. 3)', 'Hysteresis: gap between the opening and closing thresholds.'),
  ('RATIO', '1:1 to inf (def. 10:1)', 'Amount of expansion below the threshold; inf = hard gate.'),
  ('RANGE', '0 to 100 dB (def. 40)', 'Maximum reduction (floor).'),
  ('KNEE', '0 to 30 dB (def. 6)', 'Soft knee below the threshold.'),
  ('LOOKAHEAD', '0 to 10 ms (def. OFF)', 'Pre-opening; adds exactly this latency (compensated).'),
  ('ATTACK', '0.01 to 250 ms (def. 0.5)', 'Opening speed.'),
  ('HOLD', '0 to 250 ms (def. 20)', 'Minimum full-open time.'),
  ('RELEASE', '5 ms to 5 s (def. 120 ms)', 'Closing speed.'),
  ('XOVER', '200 Hz to 5 kHz (def. 1 kHz)', 'Crossover frequency: the gate only acts above it.'),
  ('OUTPUT', '−20 to +20 dB (def. 0)', 'Output gain.'),
  ('SIDE CHAIN EXT 3/4', 'on / off', 'Detection on inputs 3/4 (§ 5).'),
  ('SC HPF / SC LPF', 'OFF – 2 kHz / 500 Hz – OFF', 'Filters on the detection only.'),
  ('AUDITION', 'on / off', 'Monitor the filtered detection signal.'),
 ],
)

KB.update({
 'RM1982comp': ("Réglages saisissables : tous les potards (THRESHOLD, RATIO, KNEE, ATTACK, RELEASE, RMS, SC HPF, MAKE-UP, MIX) ; "
                "<b>off</b> accepté pour KNEE (dur), RMS (crête) et SC HPF ; <b>1.2s</b> accepté pour RELEASE.",
                "Typable controls: every knob (THRESHOLD, RATIO, KNEE, ATTACK, RELEASE, RMS, SC HPF, MAKE-UP, MIX); "
                "<b>off</b> accepted for KNEE (hard), RMS (peak) and SC HPF; <b>1.2s</b> accepted for RELEASE."),
 'RM1982De-ess': ("Réglages saisissables : THRESHOLD, RANGE, HPF, LPF (<b>off</b> = OFF), STEREO LINK, LOOKAHEAD, OUTPUT. "
                  "<b>8k</b> = 8000 Hz.",
                  "Typable controls: THRESHOLD, RANGE, HPF, LPF (<b>off</b> = OFF), STEREO LINK, LOOKAHEAD, OUTPUT. <b>8k</b> = 8000 Hz."),
 'RM1982debleed': ("Réglages saisissables : THRESHOLD, RATIO (<b>inf</b> accepté), RANGE, KNEE, LOOKAHEAD, ATTACK, HOLD, RELEASE, XOVER, "
                   "OUTPUT, CLOSE, SC HPF et SC LPF (<b>off</b> = OFF) ; <b>1.5k</b> = 1500 Hz.",
                   "Typable controls: THRESHOLD, RATIO (<b>inf</b> accepted), RANGE, KNEE, LOOKAHEAD, ATTACK, HOLD, RELEASE, XOVER, "
                   "OUTPUT, CLOSE, SC HPF and SC LPF (<b>off</b> = OFF); <b>1.5k</b> = 1500 Hz."),
})
TM.update({'RM1982comp': ('', ''), 'RM1982debleed': ('', ''),
           'RM1982De-ess': ("FabFilter et Pro-DS sont des marques de FabFilter Software Instruments.",
                            "FabFilter and Pro-DS are trademarks of FabFilter Software Instruments.")})

if __name__ == '__main__':
    for P in (COMP, DESS, DB):
        for lang in ('FR', 'EN'): print(build(P, lang))
