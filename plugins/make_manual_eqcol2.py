# Manuels RM1982Sum, RM1982maximizer, RM808screamer, RMdeathzone, RMdrumsat, RMmuffin, RMnyc21, RMrodent (FR / EN)
# python3 make_manual_eqcol2.py (dans plugins/) ; mise en page et textes communs de make_manual_dyn.py
from make_manual_dyn import KB, TM, build
from make_manual_dyn2 import presets_fr, presets_en
from make_manual_dyn3 import NOPRE_FR, NOPRE_EN
from make_manual_eqcol1 import inst, meters_fr, meters_en, ALL, ALL_EN

# Texte commun des pédales (modèles de circuit)
def pedal_fr(incal, hq_lat):
    hq = ("<b>HQ</b> : suréchantillonnage ×2 de l'étage d'écrêtage, avec 46 échantillons de latence (compensés par REAPER) ; éteint par "
          "défaut (latence nulle)." if hq_lat else
          "<b>HQ</b> : suréchantillonnage ×8 au lieu de ×4, toujours <b>sans latence</b> ; plus lourd pour le processeur.")
    return [
     "BUL:<b>IN CAL</b> (défaut %s dBu) : niveau en dBu que votre interface atteint à 0 dBFS. Le modèle travaille en volts : IN CAL lui dit "
     "quelle tension représente votre signal, pour que la pédale sature au même niveau qu'en vrai. Valeur plus haute = signal « plus "
     "fort » dans la pédale. Si votre préampli ajoute du gain, baissez IN CAL d'autant." % incal,
     "BUL:<b>ON / BYPASS</b> : clic sur le commutateur de la pédale, LED rouge allumée = en service.",
     "BUL:" + hq,
     "BUL:La LED <b>SAT</b> s'allume quand l'écrêtage travaille ; les mètres <b>IN</b> et <b>OUT</b> montrent les niveaux, le voyant "
     "<b>CLIP</b> l'écrêteur de sécurité à 0 dBFS. L'écran <b>RESPONSE</b> montre la réponse en fréquence (petit signal) du réglage.",
    ]
def pedal_en(incal, hq_lat):
    hq = ("<b>HQ</b>: ×2 oversampling of the clipping stage, with 46 samples of latency (compensated by REAPER); off by default (zero latency)."
          if hq_lat else "<b>HQ</b>: ×8 oversampling instead of ×4, still with <b>no latency</b>; heavier on the CPU.")
    return [
     "BUL:<b>IN CAL</b> (default %s dBu): the dBu level your interface reaches at 0 dBFS. The model works in volts: IN CAL tells it what voltage "
     "your signal stands for, so the pedal saturates at the same level as the real thing. Higher value = \"hotter\" signal into the pedal. If "
     "your preamp adds gain, lower IN CAL by the same amount." % incal,
     "BUL:<b>ON / BYPASS</b>: click the pedal's footswitch, red LED lit = engaged.",
     "BUL:" + hq,
     "BUL:The <b>SAT</b> LED lights when the clipping works; the <b>IN</b> and <b>OUT</b> meters show levels, the <b>CLIP</b> light the 0 dBFS "
     "safety clipper. The <b>RESPONSE</b> display shows the setting's (small-signal) frequency response.",
    ]
def tm(brand, fr_note=''):
    return ("%s est une marque de son propriétaire, citée uniquement comme référence." % brand,
            "%s is a trademark of its owner, mentioned for reference only." % brand)

# ================================================================ RM1982Sum
SUM = dict(name='RM1982Sum', img='rm1982sum_face.png', version='1.6')
SUM['FR'] = dict(
 sub="Couleur de bus de sommation analogique, avec vumètres",
 cap="La façade de RM1982Sum (rendu par le code du plug-in, couleur verte, réglages par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RM1982Sum</b> donne à un bus ou au master la couleur d'une <b>sommation analogique</b> : console à transfos, bus à VCA, sommateur "
   "passif à lampes… Chaque couleur a sa saturation, sa « glue » et une légère <b>diaphonie</b> entre les canaux qui ajoute largeur et "
   "profondeur. Même structure que RM1982Pre, mais avec 10 dB de marge de plus : la couleur reste subtile jusqu'à mi-course (+6 dB de "
   "DRIVE) et s'affirme ensuite.",
   "IMAGE",
  ]),
  ('2. Installation', inst('FR', 'RM1982Sum', 'Color', NOPRE_FR)),
  ('3. Les couleurs', ['TABLE5']),
  ('4. Gain, calibration et mesures', meters_fr('RM1982Sum')),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "<b>1.</b> Placez RM1982Sum en premier sur le bus ou le master. <b>2.</b> Réglez <b>GAIN</b> pour que le VU tourne autour de 0. "
   "<b>3.</b> Choisissez une couleur et montez <b>DRIVE</b> jusqu'à +3 à +6 dB : le mix se tient mieux, sans changer de volume.",
   "BUL:<b>Rock, pop</b> : 80 ou 2448. <b>Électro, mix moderne</b> : 4000 pour la glue. <b>Acoustique, jazz</b> : 2B.",
   "BUL:Le même RM1982Sum sur tous les sous-groupes renforce la cohérence de l'ensemble.",
  ]),
 ],
 hd5=('Couleur', 'Caractère'),
 rows5=[('80', 'Console à transfos, classe A discrète : harmonique 2 puis 2 et 3, le grave se tasse quand le bus est chargé, accent 80-250 Hz, aigus très doux, diaphonie environ −57 dB.'),
        ('4000', 'Bus à VCA : très propre à bas niveau, « glue » douce (≈1,5:1 sur les crêtes au-dessus de +6 VU), légère brillance 4-8 kHz, diaphonie environ −88 dB.'),
        ('2448', 'Ampli op discret et transfos : harmonique 3, limitation qui « mord », médiums en avant 1,5-5 kHz, grave tendu.'),
        ('2B', 'Sommation passive et triodes : harmonique 2, compression très douce et lente, chaleur 100 Hz-2 kHz, coupure sous 30 Hz et au-dessus de 18 kHz.'),
        ('32', 'Console numérique : sommation 100 % transparente.')],
)
SUM['EN'] = dict(
 sub="Analogue summing bus colour with VU meters",
 cap="The RM1982Sum panel (rendered from the plug-in code, green colour, default settings, no signal).",
 S=[
  ('1. Overview', [
   "<b>RM1982Sum</b> gives a bus or the master the colour of <b>analogue summing</b>: transformer console, VCA bus, passive tube summer… Each "
   "colour has its saturation, its \"glue\" and a slight channel <b>crosstalk</b> that adds width and depth. Same layout as RM1982Pre, but with "
   "10 dB more headroom: the colour stays subtle up to mid-travel (+6 dB of DRIVE) and grows after that.",
   "IMAGE",
  ]),
  ('2. Installation', inst('EN', 'RM1982Sum', 'Color', NOPRE_EN)),
  ('3. Colours', ['TABLE5']),
  ('4. Gain, calibration and metering', meters_en('RM1982Sum')),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "<b>1.</b> Put RM1982Sum first on the bus or master. <b>2.</b> Set <b>GAIN</b> so the VU sits around 0. <b>3.</b> Pick a colour and raise "
   "<b>DRIVE</b> to +3 to +6 dB: the mix holds together better, without changing volume.",
   "BUL:<b>Rock, pop</b>: 80 or 2448. <b>Electronic, modern mix</b>: 4000 for glue. <b>Acoustic, jazz</b>: 2B.",
   "BUL:The same RM1982Sum on every subgroup strengthens the overall cohesion.",
  ]),
 ],
 hd5=('Colour', 'Character'),
 rows5=[('80', 'Transformer console, discrete class A: 2nd then 2nd and 3rd harmonics, lows settle when the bus is loaded, 80-250 Hz emphasis, very soft highs, crosstalk about −57 dB.'),
        ('4000', 'VCA bus: very clean at low level, gentle "glue" (≈1.5:1 on peaks above +6 VU), slight 4-8 kHz sheen, crosstalk about −88 dB.'),
        ('2448', 'Discrete op-amp and transformers: 3rd harmonic, limiting that "bites", forward mids 1.5-5 kHz, tight lows.'),
        ('2B', 'Passive summing and triodes: 2nd harmonic, very soft and slow compression, 100 Hz-2 kHz warmth, roll-off below 30 Hz and above 18 kHz.'),
        ('32', 'Digital console: 100 % transparent summing.')],
)

# ================================================================ RM1982maximizer
PMX = "<b>Modern Bass</b>, <b>Guitar Sat Oompf</b>, <b>Dat Metal Kick</b>, <b>Fat Snare</b>, <b>Master Help</b>"
MX = dict(name='RM1982maximizer', img='rm1982maximizer_face.png', version='1.5')
MX['FR'] = dict(
 sub="Sonic maximizer (enhancer) de la série 1982",
 cap="La façade de RM1982maximizer (rendu par le code du plug-in, couleur verte, réglages par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RM1982maximizer</b> fonctionne comme un « sonic maximizer » à la BBE : il remet le grave et l'aigu en phase et ajoute du relief dans "
   "les deux extrêmes. Le son paraît plus net, plus défini et plus proche, sans réglage d'EQ classique.",
   "IMAGE",
   "<b>Principe</b> : un passe-tout à 700 Hz décale le grave par rapport à l'aigu ; on y ajoute un passe-bas (<b>LOW CONTOUR</b>) et un "
   "passe-haut (<b>PROCESS</b>) à 700 Hz. L'aigu ajouté est piloté dynamiquement : plus l'entrée est forte, moins il est ajouté (<b>CV</b> "
   "règle cette sensibilité). L'afficheur <b>PROCESS ACTIVITY</b> montre ce travail par canal. Latence nulle, écrêteur caché à 0 dBFS.",
   "Réécrit d'après <b>Sonic Enhancer</b> de lubomir i. ivanov (licence GPL v2 ou ultérieure) ; RM1982maximizer reste sous la même licence.",
  ]),
  ('2. Installation', inst('FR', 'RM1982maximizer', 'Color', presets_fr(PMX))),
  ('3. Réglages', ['TABLE']),
  ('4. Souris et clavier', None),
  ('5. Bien démarrer', [
   "<b>1.</b> Montez <b>PROCESS</b> vers 3 à 5 : l'aigu devient plus défini. <b>2.</b> Ajoutez <b>LOW CONTOUR</b> pour du poids dans le grave. "
   "<b>3.</b> Ajustez <b>CV</b> : plus haut, l'aigu ajouté recule davantage sur les passages forts. <b>4.</b> Compensez avec OUTPUT.",
   "BUL:<b>Basse</b> : LOW CONTOUR 4 à 6, PROCESS 2 à 3 (preset Modern Bass).",
   "BUL:<b>Master</b> : petites valeurs (1 à 2) ; comparez souvent à volume égal.",
  ]),
  ('6. Questions fréquentes', [
   "QA:NOISE FLOOR ?|Ajoute un bruit très bas (−96 dBFS) comme l'original. Éteignez-le si vous voulez un silence parfait.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('INPUT', '−12 à +12 dB', 'Niveau d\'entrée.'),
  ('LOW CONTOUR', '0 à 10', 'Grave ajouté (passe-bas 700 Hz).'),
  ('PROCESS', '0 à 10', 'Aigu ajouté (passe-haut 700 Hz), piloté par le niveau.'),
  ('CV', '0 à 10 (déf. 2)', 'Sensibilité du pilotage dynamique de PROCESS.'),
  ('OUTPUT', '−12 à +12 dB', 'Niveau de sortie.'),
  ('NOISE FLOOR', 'on / off (déf. on)', 'Bruit de fond à −96 dBFS.'),
 ],
)
MX['EN'] = dict(
 sub="Sonic maximizer (enhancer) from the 1982 series",
 cap="The RM1982maximizer panel (rendered from the plug-in code, green colour, default settings, no signal).",
 S=[
  ('1. Overview', [
   "<b>RM1982maximizer</b> works like a BBE-style \"sonic maximizer\": it puts lows and highs back in phase and adds relief at both ends. The "
   "sound feels clearer, better defined and closer, without classic EQ moves.",
   "IMAGE",
   "<b>How it works</b>: a 700 Hz all-pass shifts the lows relative to the highs; a low-pass (<b>LOW CONTOUR</b>) and a high-pass "
   "(<b>PROCESS</b>) at 700 Hz are added. The added highs are driven dynamically: the louder the input, the less is added (<b>CV</b> sets this "
   "sensitivity). The <b>PROCESS ACTIVITY</b> display shows this work per channel. Zero latency, hidden clipper at 0 dBFS.",
   "Rewritten from <b>Sonic Enhancer</b> by lubomir i. ivanov (GPL v2 or later licence); RM1982maximizer stays under the same licence.",
  ]),
  ('2. Installation', inst('EN', 'RM1982maximizer', 'Color', presets_en(PMX))),
  ('3. Controls', ['TABLE']),
  ('4. Mouse and keyboard', None),
  ('5. Getting started', [
   "<b>1.</b> Raise <b>PROCESS</b> to about 3 to 5: the highs get better defined. <b>2.</b> Add <b>LOW CONTOUR</b> for weight in the lows. "
   "<b>3.</b> Adjust <b>CV</b>: higher, the added highs back off more on loud passages. <b>4.</b> Make up with OUTPUT.",
   "BUL:<b>Bass</b>: LOW CONTOUR 4 to 6, PROCESS 2 to 3 (Modern Bass preset).",
   "BUL:<b>Master</b>: small values (1 to 2); compare often at equal volume.",
  ]),
  ('6. FAQ', [
   "QA:NOISE FLOOR?|Adds a very low noise (−96 dBFS) like the original. Turn it off if you want perfect silence.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('INPUT', '−12 to +12 dB', 'Input level.'),
  ('LOW CONTOUR', '0 to 10', 'Added lows (700 Hz low-pass).'),
  ('PROCESS', '0 to 10', 'Added highs (700 Hz high-pass), level-driven.'),
  ('CV', '0 to 10 (def. 2)', 'Sensitivity of PROCESS\'s dynamic control.'),
  ('OUTPUT', '−12 to +12 dB', 'Output level.'),
  ('NOISE FLOOR', 'on / off (def. on)', 'Noise floor at −96 dBFS.'),
 ],
)

# ================================================================ RM808screamer
SC8 = dict(name='RM808screamer', img='rm808screamer_face.png', version='1.2')
SC8['FR'] = dict(
 sub="Overdrive à bosse de médiums (modèle de circuit), inspiré de la TS808",
 cap="La façade de RM808screamer (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RM808screamer</b> modélise une overdrive à bosse de médiums inspirée de l'Ibanez TS808 Tube Screamer : saturation douce par diodes, "
   "grave resserré et médiums en avant. Sur une guitare claire, c'est un crunch chaleureux ; devant un ampli déjà saturé (RMampsim), elle "
   "resserre le grave et donne de l'attaque. Aussi intéressante sur une basse, une voix ou une batterie.",
   "IMAGE",
   "Le modèle suit le circuit (étage d'écrêtage à 720 Hz avec diodes dans la contre-réaction, tonalité active, buffers) et a été <b>calibré "
   "sur une vraie pédale</b> : écart moyen d'environ 1,3 dB par tiers d'octave sur 8 réglages mesurés.",
  ]),
  ('2. Installation', inst('FR', 'RM808screamer', 'Color', NOPRE_FR)),
  ('3. Réglages', ['TABLE']),
  ('4. Calibration, bypass et HQ', pedal_fr('0', True) + [
   "Les mesures ont été faites avec une entrée Hi-Z à son gain minimum (+12,2 dBu à 0 dBFS) : pour retrouver exactement la pédale, IN CAL = "
   "12,2 moins le gain ajouté par votre préampli."]),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "BUL:<b>Crunch sur ampli clair</b> : OVERDRIVE 5 à 7, TONE 5, LEVEL pour retrouver le volume.",
   "BUL:<b>Booster devant un ampli saturé</b> : OVERDRIVE 0 à 2, TONE 6 à 7, LEVEL 8 à 10 : le grave se resserre, l'attaque ressort.",
   "BUL:<b>Basse</b> : OVERDRIVE bas et mélange en parallèle (envoi vers une autre piste) pour garder le grave.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('OVERDRIVE', '0 à 10 (déf. 2)', 'Gain et écrêtage.'),
  ('TONE', '0 à 10 (déf. 7)', 'Sombre à brillant.'),
  ('LEVEL', '0 à 10 (déf. 8)', 'Volume de sortie.'),
  ('IN CAL', '−12 à +24 dBu (déf. 0)', 'Niveau de l\'interface pour 0 dBFS (§ 4).'),
  ('ON / BYPASS', 'clic', 'Bypass (seuls les buffers restent, comme la vraie pédale).'),
  ('HQ', 'on / off', 'Suréchantillonnage ×2 (46 échantillons de latence).'),
 ],
)
SC8['EN'] = dict(
 sub="Mid-hump overdrive (circuit model), inspired by the TS808",
 cap="The RM808screamer panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RM808screamer</b> models a mid-hump overdrive inspired by the Ibanez TS808 Tube Screamer: soft diode clipping, tightened lows and "
   "forward mids. On a clean guitar it is a warm crunch; in front of an already driven amp (RMampsim) it tightens the lows and adds attack. "
   "Also interesting on bass, vocals or drums.",
   "IMAGE",
   "The model follows the circuit (720 Hz clipping stage with diodes in the feedback loop, active tone, buffers) and was <b>calibrated on a "
   "real pedal</b>: average deviation of about 1.3 dB per third-octave over 8 measured settings.",
  ]),
  ('2. Installation', inst('EN', 'RM808screamer', 'Color', NOPRE_EN)),
  ('3. Controls', ['TABLE']),
  ('4. Calibration, bypass and HQ', pedal_en('0', True) + [
   "Measurements were made with a Hi-Z input at minimum gain (+12.2 dBu at 0 dBFS): to match the pedal exactly, IN CAL = 12.2 minus the gain "
   "added by your preamp."]),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "BUL:<b>Crunch on a clean amp</b>: OVERDRIVE 5 to 7, TONE 5, LEVEL to match the volume.",
   "BUL:<b>Boost in front of a driven amp</b>: OVERDRIVE 0 to 2, TONE 6 to 7, LEVEL 8 to 10: the lows tighten, the attack comes forward.",
   "BUL:<b>Bass</b>: low OVERDRIVE and parallel blend (send to another track) to keep the lows.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('OVERDRIVE', '0 to 10 (def. 2)', 'Gain and clipping.'),
  ('TONE', '0 to 10 (def. 7)', 'Dark to bright.'),
  ('LEVEL', '0 to 10 (def. 8)', 'Output volume.'),
  ('IN CAL', '−12 to +24 dBu (def. 0)', 'Interface level at 0 dBFS (§ 4).'),
  ('ON / BYPASS', 'click', 'Bypass (only the buffers remain, like the real pedal).'),
  ('HQ', 'on / off', '×2 oversampling (46 samples of latency).'),
 ],
)

# ================================================================ RMdeathzone
DZ = dict(name='RMdeathzone', img='rmdeathzone_face.png', version='1.2')
DZ['FR'] = dict(
 sub="Distorsion à très haut gain (modèle de circuit), inspirée de la MT-2",
 cap="La façade de RMdeathzone (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RMdeathzone</b> modélise une distorsion métal à très haut gain inspirée de la Boss MT-2 Metal Zone : énormément de gain, écrêtage dur "
   "par diodes et un égaliseur paramétrique très efficace après la distorsion (grave, médium à fréquence réglable, aigu).",
   "IMAGE",
   "Modèle d'après le schéma (valeurs publiées, quelques valeurs supposées) : étage d'entrée à gyrateur (bosse vers 1 kHz), étage de gain "
   "×2 à ×252, diodes, filtres et EQ. Suréchantillonnage interne ×4 (×8 avec HQ) <b>sans latence</b>. L'écran <b>EQ RESPONSE</b> montre la "
   "courbe après la distorsion.",
  ]),
  ('2. Installation', inst('FR', 'RMdeathzone', 'Color', NOPRE_FR)),
  ('3. Réglages', ['TABLE']),
  ('4. Calibration, bypass et HQ', pedal_fr('−4', False)),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "BUL:<b>Rythmique métal</b> : DIST 5 à 7, LOW +3 à +6, MIDDLE −6 vers 700 Hz à 1 kHz, HIGH +3, ANTI HISS vers 10 kHz.",
   "BUL:<b>Solo</b> : MIDDLE +6 vers 1,5 à 2 kHz pour passer devant le mix.",
   "BUL:Le grand gain fait ressortir le bruit : un RM1982Gate juste avant aide entre les phrases.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('DIST', '0 à 10 (déf. 5)', 'Gain et écrêtage.'),
  ('LEVEL', '0 à 10 (déf. 5)', 'Volume de sortie.'),
  ('LOW', '−15 à +15 dB', 'Grave (105 Hz).'),
  ('MIDDLE / MID FREQ', '−15 à +15 dB / 200 Hz – 5 kHz', 'Médium paramétrique (déf. 1 kHz).'),
  ('HIGH', '−15 à +15 dB', 'Plateau d\'aigus.'),
  ('ANTI HISS', '6 à 16 kHz (déf. 16)', 'Passe-bas 24 dB/oct pour retirer le souffle.'),
  ('IN CAL / ON / HQ', '', 'Voir § 4.'),
 ],
)
DZ['EN'] = dict(
 sub="Very high-gain distortion (circuit model), inspired by the MT-2",
 cap="The RMdeathzone panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RMdeathzone</b> models a very high-gain metal distortion inspired by the Boss MT-2 Metal Zone: huge gain, hard diode clipping and a very "
   "effective parametric EQ after the distortion (low, sweepable mid, high).",
   "IMAGE",
   "Schematic-based model (published values, a few assumed ones): gyrator input stage (bump around 1 kHz), ×2 to ×252 gain stage, diodes, "
   "filters and EQ. Internal ×4 oversampling (×8 with HQ) <b>with no latency</b>. The <b>EQ RESPONSE</b> display shows the curve after the distortion.",
  ]),
  ('2. Installation', inst('EN', 'RMdeathzone', 'Color', NOPRE_EN)),
  ('3. Controls', ['TABLE']),
  ('4. Calibration, bypass and HQ', pedal_en('−4', False)),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "BUL:<b>Metal rhythm</b>: DIST 5 to 7, LOW +3 to +6, MIDDLE −6 around 700 Hz to 1 kHz, HIGH +3, ANTI HISS around 10 kHz.",
   "BUL:<b>Lead</b>: MIDDLE +6 around 1.5 to 2 kHz to cut through the mix.",
   "BUL:High gain brings out noise: an RM1982Gate just before helps between phrases.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('DIST', '0 to 10 (def. 5)', 'Gain and clipping.'),
  ('LEVEL', '0 to 10 (def. 5)', 'Output volume.'),
  ('LOW', '−15 to +15 dB', 'Low (105 Hz).'),
  ('MIDDLE / MID FREQ', '−15 to +15 dB / 200 Hz – 5 kHz', 'Parametric mid (def. 1 kHz).'),
  ('HIGH', '−15 to +15 dB', 'High shelf.'),
  ('ANTI HISS', '6 to 16 kHz (def. 16)', '24 dB/oct low-pass to remove hiss.'),
  ('IN CAL / ON / HQ', '', 'See § 4.'),
 ],
)

# ================================================================ RMdrumsat
DS = dict(name='RMdrumsat', img='rmdrumsat_face.png', version='1.3')
DS['FR'] = dict(
 sub="Saturateur de batterie (EQ miroir et saturation « 4000 »)",
 cap="La façade de RMdrumsat (rendu par le code du plug-in, couleur verte, réglages par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RMdrumsat</b> sature la batterie sans que le grave ne fasse baver ou pomper la distorsion. Avant la saturation, le grave est baissé de "
   "12 dB (plateau grave à 1 kHz) ; après, il est rendu à l'identique par le filtre inverse exact. Ce sont donc les attaques, la caisse claire "
   "et les cymbales qui se colorent, pendant que grosse caisse et toms restent propres.",
   "IMAGE",
   "La saturation est la couleur <b>4000</b> de RM1982Pre (circuit intégré sans transfo : propre jusqu'à environ +17 dB au-dessus du 0 VU, "
   "puis écrêtage net). Tant que la saturation ne travaille pas, la sortie est identique à l'entrée. Le petit écran <b>MIRROR EQ</b> montre "
   "les deux filtres ; la LED <b>SAT</b> s'allume quand la saturation agit.",
  ]),
  ('2. Installation', inst('FR', 'RMdrumsat', 'Color', NOPRE_FR)),
  ('3. Gain, calibration et mesures', meters_fr('RMdrumsat')),
  ('4. Souris et clavier', None),
  ('5. Bien démarrer', [
   "<b>1.</b> Mettez RMdrumsat sur le bus batterie. <b>2.</b> Réglez GAIN pour que le VU tourne autour de 0. <b>3.</b> Montez <b>DRIVE</b> : "
   "+6 dB pour de la densité, +12 à +18 dB pour une batterie qui « crache ». Le volume ne bouge pas.",
   "BUL:Sur une caisse claire seule, DRIVE +10 dB et plus donne du claquement sans perdre le corps.",
  ]),
 ],
)
DS['EN'] = dict(
 sub="Drum saturator (mirror EQ and \"4000\" saturation)",
 cap="The RMdrumsat panel (rendered from the plug-in code, green colour, default settings, no signal).",
 S=[
  ('1. Overview', [
   "<b>RMdrumsat</b> saturates drums without the lows making the distortion muddy or pump. Before the saturation, the lows are lowered by "
   "12 dB (low shelf at 1 kHz); after it, they are given back exactly by the inverse filter. So it is the attacks, snare and cymbals that get "
   "coloured, while kick and toms stay clean.",
   "IMAGE",
   "The saturation is RM1982Pre's <b>4000</b> colour (transformerless IC: clean up to about +17 dB above 0 VU, then clean clipping). As long "
   "as the saturation is not working, the output is identical to the input. The small <b>MIRROR EQ</b> display shows both filters; the "
   "<b>SAT</b> LED lights when the saturation acts.",
  ]),
  ('2. Installation', inst('EN', 'RMdrumsat', 'Color', NOPRE_EN)),
  ('3. Gain, calibration and metering', meters_en('RMdrumsat')),
  ('4. Mouse and keyboard', None),
  ('5. Getting started', [
   "<b>1.</b> Put RMdrumsat on the drum bus. <b>2.</b> Set GAIN so the VU sits around 0. <b>3.</b> Raise <b>DRIVE</b>: +6 dB for density, +12 "
   "to +18 dB for drums that \"spit\". The volume does not move.",
   "BUL:On a snare alone, DRIVE +10 dB and up gives crack without losing body.",
  ]),
 ],
)

# ================================================================ RMmuffin
MU = dict(name='RMmuffin', img='rmmuffin_face.png', version='1.2')
MU['FR'] = dict(
 sub="Fuzz à fort sustain (modèle de circuit, 4 versions), inspirée de la Big Muff",
 cap="La façade de RMmuffin (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RMmuffin</b> modélise une fuzz à fort sustain inspirée de l'Electro-Harmonix Big Muff Pi : deux étages d'écrêtage à diodes en cascade "
   "et un filtre de tonalité passif qui creuse les médiums. Le son est épais, soutenu, idéal pour les guitares stoner, grunge ou shoegaze, et "
   "étonnant sur une basse ou un synthé.",
   "IMAGE",
   "Modèle d'après les schémas publiés (sans capture de référence, réglage final à l'oreille). Suréchantillonnage interne ×4 (×8 avec HQ) "
   "<b>sans latence</b>. L'écran <b>TONE RESPONSE</b> montre le creux de médiums du réglage TONE.",
  ]),
  ('2. Installation', inst('FR', 'RMmuffin', 'Color', NOPRE_FR)),
  ('3. Réglages et versions', ['TABLE']),
  ('4. Calibration, bypass et HQ', pedal_fr('−4', False)),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "BUL:<b>Mur de fuzz</b> : US, SUSTAIN 7 à 10, TONE 5 à 6.",
   "BUL:<b>Plus de médiums dans le mix</b> : RAM, ou TONE vers une extrémité (le creux est le plus profond au milieu).",
   "BUL:<b>Basse</b> : USSR pour le grave, SUSTAIN 4 à 6.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('SUSTAIN', '0 à 10 (déf. 5)', 'Gain et sustain.'),
  ('TONE', '0 à 10 (déf. 5)', 'Sombre à brillant, creux de médiums au milieu.'),
  ('VOLUME', '0 à 10 (déf. 5)', 'Volume de sortie.'),
  ('MODEL US', '', 'NYC : creux de médiums profond, serré et agressif.'),
  ('MODEL RAM', '', 'Ram\'s Head : plus de médiums, plus doux.'),
  ('MODEL USSR', '', 'Green Russian : grave énorme, plus sombre, creux plus bas.'),
  ('MODEL TRI', '', 'Triangle : moins de gain, ouvert et brillant.'),
  ('IN CAL / ON / HQ', '', 'Voir § 4.'),
 ],
)
MU['EN'] = dict(
 sub="Sustaining fuzz (circuit model, 4 versions), inspired by the Big Muff",
 cap="The RMmuffin panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RMmuffin</b> models a sustaining fuzz inspired by the Electro-Harmonix Big Muff Pi: two cascaded diode clipping stages and a passive tone "
   "filter that scoops the mids. The sound is thick and sustained, ideal for stoner, grunge or shoegaze guitars, and surprising on bass or synth.",
   "IMAGE",
   "Model based on published schematics (no reference capture, final tuning by ear). Internal ×4 oversampling (×8 with HQ) <b>with no "
   "latency</b>. The <b>TONE RESPONSE</b> display shows the mid scoop of the TONE setting.",
  ]),
  ('2. Installation', inst('EN', 'RMmuffin', 'Color', NOPRE_EN)),
  ('3. Controls and versions', ['TABLE']),
  ('4. Calibration, bypass and HQ', pedal_en('−4', False)),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "BUL:<b>Wall of fuzz</b>: US, SUSTAIN 7 to 10, TONE 5 to 6.",
   "BUL:<b>More mids in the mix</b>: RAM, or TONE towards one end (the scoop is deepest in the middle).",
   "BUL:<b>Bass</b>: USSR for low end, SUSTAIN 4 to 6.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('SUSTAIN', '0 to 10 (def. 5)', 'Gain and sustain.'),
  ('TONE', '0 to 10 (def. 5)', 'Dark to bright, mid scoop in the middle.'),
  ('VOLUME', '0 to 10 (def. 5)', 'Output volume.'),
  ('MODEL US', '', 'NYC: deep mid scoop, tight and aggressive.'),
  ('MODEL RAM', '', 'Ram\'s Head: more mids, smoother.'),
  ('MODEL USSR', '', 'Green Russian: huge lows, darker, lower scoop.'),
  ('MODEL TRI', '', 'Triangle: less gain, open and bright.'),
  ('IN CAL / ON / HQ', '', 'See § 4.'),
 ],
)

# ================================================================ RMnyc21
PNY = ("<b>Modern Crunch</b>, <b>Modern Dirt</b>, <b>Sub and Funky</b>, <b>Classic Studio Tube</b>, <b>Maxwell Murder</b>, <b>Soft Pop</b>, "
       "<b>Candy Tank</b>")
NY = dict(name='RMnyc21', img='rmnyc21_face.png', version='1.4')
NY['FR'] = dict(
 sub="Préampli / DI pour basse (modèle de circuit), inspiré du SansAmp Bass Driver",
 cap="La façade de RMnyc21 (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RMnyc21</b> s'inspire du Tech 21 SansAmp Bass Driver DI, le préampli de basse qu'on trouve sur scène et en studio : un son d'ampli et de "
   "baffle directement en DI, du clair rond au grain saturé, avec un mélange de la voie saturée et de la voie directe.",
   "IMAGE",
   "<b>Voie saturée</b> : passe-haut → creux de médiums (comblé par MID, déplacé par SHIFT) → PRESENCE → DRIVE → écrêtage doux asymétrique → "
   "couleur ampli / baffle. <b>Voie directe</b> : passe-haut 25 Hz et léger plateau. <b>BLEND</b> mélange les deux (en phase), puis LOW / HIGH "
   "et LEVEL. Suréchantillonnage ×4 (×8 avec HQ) <b>sans latence</b>. Modèle calibré sur 17 rendus d'un modèle de référence.",
  ]),
  ('2. Installation', inst('FR', 'RMnyc21', 'Color', presets_fr(PNY))),
  ('3. Réglages', ['TABLE']),
  ('4. Calibration, bypass et HQ', pedal_fr('−4', False)),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "BUL:<b>Rond et clair</b> : DRIVE 2 à 3, BLEND 5 à 7, PRESENCE 4.",
   "BUL:<b>Grain rock</b> : DRIVE 6 à 8, BLEND 10, MID 3 à 5 pour sortir dans le mix.",
   "BUL:<b>Garder le sub avec beaucoup de drive</b> : BLEND vers 6 à 8 (la voie directe apporte le grave propre), SUB bas.",
   "BUL:<b>Slap, funk</b> : preset Sub and Funky, PRESENCE plus haut.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('LEVEL', '0 à 10 (déf. 5)', 'Volume de sortie.'),
  ('DRIVE', '0 à 10 (déf. 5)', 'Gain et grain de la voie saturée.'),
  ('SUB', '0 à 10 (déf. 3)', 'Coupe-bas, jusqu\'à aucune coupure à 0.'),
  ('LOW / HIGH', '0 à 10', 'Grave et aigu, actifs quel que soit BLEND.'),
  ('BLEND', '0 à 10 (déf. 10)', '0 = voie directe propre, 10 = voie saturée seule.'),
  ('PRESENCE', '0 à 10 (déf. 7,1)', 'Attaque et grognement (plateau et bosse haut-médium).'),
  ('MID / SHIFT', '0 à 10 / 160 Hz – 1,6 kHz', 'Comble le creux de médiums / déplace sa fréquence (déf. 724 Hz).'),
  ('IN CAL / ON / HQ', '', 'Voir § 4.'),
 ],
)
NY['EN'] = dict(
 sub="Bass preamp / DI (circuit model), inspired by the SansAmp Bass Driver",
 cap="The RMnyc21 panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RMnyc21</b> is inspired by the Tech 21 SansAmp Bass Driver DI, the bass preamp found on stages and in studios: an amp-and-cab sound "
   "straight to DI, from round clean to driven grit, with a blend of the driven path and the direct path.",
   "IMAGE",
   "<b>Driven path</b>: high-pass → mid notch (filled by MID, moved by SHIFT) → PRESENCE → DRIVE → soft asymmetric clipping → amp / cab voicing. "
   "<b>Direct path</b>: 25 Hz high-pass and slight shelf. <b>BLEND</b> mixes both (in phase), then LOW / HIGH and LEVEL. ×4 oversampling (×8 with "
   "HQ) <b>with no latency</b>. Model calibrated on 17 renders of a reference model.",
  ]),
  ('2. Installation', inst('EN', 'RMnyc21', 'Color', presets_en(PNY))),
  ('3. Controls', ['TABLE']),
  ('4. Calibration, bypass and HQ', pedal_en('−4', False)),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "BUL:<b>Round and clean</b>: DRIVE 2 to 3, BLEND 5 to 7, PRESENCE 4.",
   "BUL:<b>Rock grit</b>: DRIVE 6 to 8, BLEND 10, MID 3 to 5 to cut through the mix.",
   "BUL:<b>Keep the sub with lots of drive</b>: BLEND around 6 to 8 (the direct path brings clean lows), SUB low.",
   "BUL:<b>Slap, funk</b>: Sub and Funky preset, higher PRESENCE.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('LEVEL', '0 to 10 (def. 5)', 'Output volume.'),
  ('DRIVE', '0 to 10 (def. 5)', 'Gain and grit of the driven path.'),
  ('SUB', '0 to 10 (def. 3)', 'Low cut, down to no cut at 0.'),
  ('LOW / HIGH', '0 to 10', 'Bass and treble, active at any BLEND.'),
  ('BLEND', '0 to 10 (def. 10)', '0 = clean direct path, 10 = driven path only.'),
  ('PRESENCE', '0 to 10 (def. 7.1)', 'Attack and growl (shelf and upper-mid bump).'),
  ('MID / SHIFT', '0 to 10 / 160 Hz – 1.6 kHz', 'Fills the mid notch / moves its frequency (def. 724 Hz).'),
  ('IN CAL / ON / HQ', '', 'See § 4.'),
 ],
)

# ================================================================ RMrodent
RO = dict(name='RMrodent', img='rmrodent_face.png', version='1.2')
RO['FR'] = dict(
 sub="Distorsion à ampli op (modèle de circuit), inspirée de la RAT",
 cap="La façade de RMrodent (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RMrodent</b> modélise une distorsion à ampli op inspirée de la ProCo RAT : un ampli op poussé jusqu'à environ 67 dB de gain, un "
   "écrêtage dur par diodes et un filtre passe-bas réglable (FILTER). Du crunch à la fuzz grasse, c'est l'une des distorsions les plus "
   "polyvalentes, aussi appréciée sur basse et sur batterie.",
   "IMAGE",
   "Modèle du circuit (bande passante limitée de l'ampli op, diodes et filtre résolus ensemble) calibré sur 8 rendus d'un modèle de "
   "référence. L'écran <b>RESPONSE</b> montre la réponse du réglage.",
  ]),
  ('2. Installation', inst('FR', 'RMrodent', 'Color', NOPRE_FR)),
  ('3. Réglages', ['TABLE']),
  ('4. Calibration, bypass et HQ', pedal_fr('−4', True)),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "BUL:<b>Crunch</b> : DISTORTION 3 à 4, FILTER 3 à 5.",
   "BUL:<b>Distorsion lead</b> : DISTORTION 6 à 8, FILTER 4 à 6.",
   "BUL:<b>Fuzz grasse</b> : DISTORTION 10, FILTER 6 à 8 (plus sombre).",
   "BUL:<b>Batterie en parallèle</b> : DISTORTION 7, FILTER 5, puis mélange discret sur une piste séparée.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('DISTORTION', '0 à 10 (déf. 5)', 'Gain de l\'ampli op (jusqu\'à ~67 dB) et écrêtage.'),
  ('FILTER', '0 à 10 (déf. 5)', 'Passe-bas : 0 = brillant, 10 = sombre.'),
  ('VOLUME', '0 à 10 (déf. 5)', 'Volume de sortie.'),
  ('IN CAL / ON / HQ', '', 'Voir § 4 (bypass vrai, transparent).'),
 ],
)
RO['EN'] = dict(
 sub="Op-amp distortion (circuit model), inspired by the RAT",
 cap="The RMrodent panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RMrodent</b> models an op-amp distortion inspired by the ProCo RAT: an op-amp pushed up to about 67 dB of gain, hard diode clipping and "
   "an adjustable low-pass filter (FILTER). From crunch to fat fuzz, it is one of the most versatile distortions, also loved on bass and drums.",
   "IMAGE",
   "Circuit model (op-amp limited bandwidth, diodes and filter solved together) calibrated on 8 renders of a reference model. The "
   "<b>RESPONSE</b> display shows the setting's response.",
  ]),
  ('2. Installation', inst('EN', 'RMrodent', 'Color', NOPRE_EN)),
  ('3. Controls', ['TABLE']),
  ('4. Calibration, bypass and HQ', pedal_en('−4', True)),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "BUL:<b>Crunch</b>: DISTORTION 3 to 4, FILTER 3 to 5.",
   "BUL:<b>Lead distortion</b>: DISTORTION 6 to 8, FILTER 4 to 6.",
   "BUL:<b>Fat fuzz</b>: DISTORTION 10, FILTER 6 to 8 (darker).",
   "BUL:<b>Parallel drums</b>: DISTORTION 7, FILTER 5, then a discreet blend on a separate track.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('DISTORTION', '0 to 10 (def. 5)', 'Op-amp gain (up to ~67 dB) and clipping.'),
  ('FILTER', '0 to 10 (def. 5)', 'Low-pass: 0 = bright, 10 = dark.'),
  ('VOLUME', '0 to 10 (def. 5)', 'Output volume.'),
  ('IN CAL / ON / HQ', '', 'See § 4 (true, transparent bypass).'),
 ],
)

for n in ('RM1982Sum', 'RM1982maximizer', 'RM808screamer', 'RMdeathzone', 'RMdrumsat', 'RMmuffin', 'RMnyc21', 'RMrodent'):
    KB[n] = (ALL, ALL_EN)
TM.update({
 'RM1982Sum': ("Les numéros des couleurs évoquent des appareils dont les noms appartiennent à leurs propriétaires respectifs.",
               "Colour numbers refer to units whose names belong to their respective owners."),
 'RM1982maximizer': ("BBE et Sonic Maximizer sont des marques de BBE Sound.", "BBE and Sonic Maximizer are trademarks of BBE Sound."),
 'RM808screamer': ("Ibanez et Tube Screamer sont des marques de Hoshino Gakki.", "Ibanez and Tube Screamer are trademarks of Hoshino Gakki."),
 'RMdeathzone': ("Boss et Metal Zone sont des marques de Roland Corporation.", "Boss and Metal Zone are trademarks of Roland Corporation."),
 'RMdrumsat': ('', ''),
 'RMmuffin': ("Electro-Harmonix et Big Muff sont des marques de New Sensor Corp.", "Electro-Harmonix and Big Muff are trademarks of New Sensor Corp."),
 'RMnyc21': ("Tech 21 et SansAmp sont des marques de Tech 21 NYC.", "Tech 21 and SansAmp are trademarks of Tech 21 NYC."),
 'RMrodent': ("ProCo et RAT sont des marques de ProCo Sound.", "ProCo and RAT are trademarks of ProCo Sound."),
})

if __name__ == '__main__':
    for P in (SUM, MX, SC8, DZ, DS, MU, NY, RO):
        for lang in ('FR', 'EN'): print(build(P, lang))
