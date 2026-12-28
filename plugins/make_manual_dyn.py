# Manuels RM2A, RM3A, RM160A (FR / EN) - reportlab + DejaVu (mise en page reprise de RMHardsim/make_manual_hardsim.py)
# python3 make_manual_dyn.py (dans plugins/) -> RM2A/, RM3A/, RM160A/ : <nom>_manuel_FR.pdf, <nom>_manual_EN.pdf
# Images : façades rendues par l'émulateur EEL à partir du code des plug-ins (rm2a_face.png, rm3a_face.png, rm160a_face.png)
import os
from PIL import Image as PILImage
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import PageBreak, BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('DV', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DVB', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
ACC = colors.HexColor('#6cd9c7'); DARK = colors.HexColor('#1d1f23'); GREY = colors.HexColor('#5b5f66'); TEAL = colors.HexColor('#2a9d8f')
HERE = os.path.dirname(os.path.abspath(__file__))
MAN = 'https://github.com/renothestraws/reno-mellow-manuals/raw/main/plugins/'
REPO = 'https://raw.githubusercontent.com/renothestraws/reno-mellow/main/index.xml'
PKG = 'https://github.com/renothestraws/reno-mellow/raw/main/packages/'

# ---------------------------------------------------------------- textes communs
def install_fr(n):
    return [
     "BUL:<b>ReaPack</b> : ajoutez le dépôt ReNo Mellow (<i>%s</i>), puis Extensions &gt; ReaPack &gt; Browse packages, "
     "catégorie <b>Dynamics</b> → <b>%s</b>, clic droit &gt; Install, puis Apply. Les mises à jour arrivent ensuite automatiquement." % (REPO, n),
     "BUL:<b>Sans ReaPack</b> : téléchargez <b><link href='%s%s.ReaperPkg' color='#2a9d8f'>%s.ReaperPkg</link></b> et glissez-le dans la fenêtre de REAPER." % (PKG, n, n),
     "Le plug-in apparaît ensuite dans la liste des effets sous le nom <b>JS: %s</b>. Il fonctionne en stéréo (ou en mono sur une piste mono)." % n,
    ]
def install_en(n):
    return [
     "BUL:<b>ReaPack</b>: add the ReNo Mellow repository (<i>%s</i>), then Extensions &gt; ReaPack &gt; Browse packages, "
     "category <b>Dynamics</b> → <b>%s</b>, right-click &gt; Install, then Apply. Updates then arrive automatically." % (REPO, n),
     "BUL:<b>Without ReaPack</b>: download <b><link href='%s%s.ReaperPkg' color='#2a9d8f'>%s.ReaperPkg</link></b> and drag it into the REAPER window." % (PKG, n, n),
     "The plug-in then shows up in the FX browser as <b>JS: %s</b>. It works in stereo (or mono on a mono track)." % n,
    ]
CAL_FR = [
 "Comme tous les clones ReNo Mellow, %s est calibré comme en studio : <b>0 VU = +4 dBu = −18 dBFS</b> (donc 0 dBFS = +22 dBu). "
 "Un signal qui tourne autour de −18 dBFS RMS se comporte comme un signal à niveau nominal dans l'appareil d'origine.",
 "<b>CALIB</b> (−12 à +12 dB) est un trim placé <b>avant</b> l'entrée et compensé à l'inverse en sortie : +5 dB de CALIB envoient "
 "5 dB de plus dans le compresseur et retirent 5 dB à la sortie. On change donc la quantité de compression <b>sans changer le niveau</b>. "
 "Pratique quand vos pistes sont enregistrées plus fort ou plus faible que −18 dBFS.",
 "En sortie, un <b>écrêteur de sécurité à 0 dBFS</b>, invisible et toujours actif, empêche tout dépassement. S'il travaille, c'est que le niveau "
 "de sortie est trop haut : baissez le gain de sortie.",
]
CAL_EN = [
 "Like every ReNo Mellow clone, %s uses studio calibration: <b>0 VU = +4 dBu = −18 dBFS</b> (so 0 dBFS = +22 dBu). "
 "A signal averaging around −18 dBFS RMS behaves like a nominal-level signal in the original unit.",
 "<b>CALIB</b> (−12 to +12 dB) is a trim placed <b>before</b> the input and compensated in reverse at the output: +5 dB of CALIB drives "
 "the compressor 5 dB harder and takes 5 dB off the output. You change the amount of compression <b>without changing the level</b>. "
 "Handy when your tracks were recorded hotter or quieter than −18 dBFS.",
 "At the output, an invisible, always-on <b>safety clipper at 0 dBFS</b> prevents any overs. If it works, the output level is too high: "
 "turn the output gain down.",
]
def ui_fr(extra):
    return ['TABLE2'], [
     ('Glisser vers le haut / le bas', 'Tourner un potard. <b>Maj</b> (Shift) enfoncé = réglage fin.'),
     ('Ctrl-clic (Cmd-clic sur Mac)', 'Remet le potard à sa valeur par défaut.'),
     ('Double-clic sur un potard', 'Saisie au clavier : tapez la valeur, <b>Entrée</b> pour valider, <b>Échap</b> pour annuler, Retour arrière pour effacer. '
      'La virgule et le point sont acceptés. ' + extra),
     ('Clic sur un interrupteur ou un bouton', 'Bascule le réglage.'),
     ('Double-clic sur le nom du plug-in', 'Couleur d\'accent verte (par défaut) ou orange, mémorisée avec le projet.'),
     ('Coin de la fenêtre flottante', 'Tirez-le pour agrandir ou réduire la façade : elle suit la taille de la fenêtre.'),
    ]
def ui_en(extra):
    return ['TABLE2'], [
     ('Drag up / down', 'Turn a knob. Hold <b>Shift</b> for fine adjustment.'),
     ('Ctrl-click (Cmd-click on Mac)', 'Resets the knob to its default value.'),
     ('Double-click a knob', 'Keyboard entry: type the value, <b>Enter</b> to confirm, <b>Esc</b> to cancel, Backspace to erase. '
      'Both comma and dot are accepted. ' + extra),
     ('Click a switch or button', 'Toggles the setting.'),
     ('Double-click the plug-in name', 'Green (default) or orange accent colour, saved with the project.'),
     ('Floating window corner', 'Drag it to enlarge or shrink the panel: it follows the window size.'),
    ]
PRESET_FR = ("Pas de presets d'usine : utilisez le bouton <b>+</b> (Presets) de la fenêtre d'effet de REAPER pour enregistrer vos réglages. "
             "Tous les réglages sont automatisables.")
PRESET_EN = ("No factory presets: use the <b>+</b> (Presets) button of the REAPER FX window to save your settings. "
             "Every setting can be automated.")

# ---------------------------------------------------------------- RM2A
RM2A = dict(name='RM2A', img='rm2a_face.png', version='1.5')
RM2A['FR'] = dict(
 sub="Leveler optique à lampes inspiré du LA-2A",
 cap="La façade de RM2A (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RM2A</b> reproduit le comportement d'un compresseur optique à lampes de type LA-2A : deux potards, un vumètre, et une compression "
   "douce et musicale qui « suit » la voix ou l'instrument plutôt que de l'écraser. C'est l'outil classique pour niveler une voix, une basse "
   "ou un bus sans y penser.",
   "IMAGE",
   "Le cœur du plug-in est un modèle de la <b>cellule optique T4</b> : un panneau lumineux éclaire une photorésistance, qui atténue le signal. "
   "La lumière suit la puissance du signal (détection RMS sur 5 ms), l'attaque est d'environ <b>10 ms</b>, et le relâchement se fait "
   "<b>en deux temps</b> : environ 60 % de la compression se relâche en ~30 ms, le reste en <b>0,5 à 5 s</b> selon la « mémoire » de la cellule. "
   "Plus la compression a été longue et profonde, plus la cellule est lente à revenir, exactement comme sur l'appareil réel.",
   "<b>Chaîne du signal</b> : entrée → CALIB → transfo d'entrée (ANALOG) → cellule optique (side-chain en contre-réaction, prélevé après "
   "la cellule) → GAIN → étage de sortie à lampes (légères harmoniques 2 et 3) → filtres VINTAGE → compensation du CALIB → écrêteur 0 dBFS.",
   "Il n'y a <b>ni attaque, ni relâchement, ni ratio, ni seuil</b> à régler : tout vient du comportement de la cellule. Le ratio est d'environ "
   "3:1 en COMPRESS, avec un genou très doux. Réduction maximale : 40 dB. Latence : zéro.",
  ]),
  ('2. Installation', install_fr('RM2A') + [PRESET_FR]),
  ('3. Calibration', [p % 'RM2A' if '%s' in p else p for p in CAL_FR] + [
   "Repère : <b>PEAK REDUCTION à 50</b>, mode COMPRESS, une sinusoïde à 0 VU (−18 dBFS RMS) donne <b>1 dB</b> de réduction (début du genou). "
   "<b>GAIN à 40</b> = gain unitaire.",
  ]),
  ('4. Réglages', ['TABLE']),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "<b>1.</b> Laissez GAIN à 40 et le vumètre sur <b>GR</b>. <b>2.</b> Montez <b>PEAK REDUCTION</b> jusqu'à voir l'aiguille descendre de "
   "3 à 6 dB sur les passages forts. <b>3.</b> Passez le vumètre sur <b>OUT</b> et remontez <b>GAIN</b> pour retrouver le niveau d'avant "
   "(comparez avec le bouton de contournement de REAPER).",
   "Points de départ (à ajuster à l'oreille) :",
   "BUL:<b>Voix</b> : COMPRESS, 3 à 6 dB de réduction. La cellule lente garde la voix devant sans pompage.",
   "BUL:<b>Basse</b> : LIMIT pour tenir les notes fortes, 4 à 8 dB sur les attaques.",
   "BUL:<b>Bus ou groupe</b> : COMPRESS, STEREO LINK allumé, 1 à 3 dB seulement pour « coller ».",
   "BUL:<b>Couleur</b> : ANALOG et VINTAGE allumés donnent un son plus rond et plus sombre, même avec peu de compression.",
   "Si la compression vous semble trop lente au départ d'une phrase, c'est normal : c'est la signature d'un opto. Pour des attaques plus "
   "rapides, essayez RM3A (cellule plus rapide) ou RM1176.",
  ]),
  ('7. Questions fréquentes', [
   "QA:Pourquoi l'aiguille revient-elle lentement ?|C'est la mémoire de la cellule optique : après une longue compression, la seconde partie "
   "du relâchement peut durer jusqu'à 5 s. Le son reste naturel parce que la majeure partie revient vite (~30 ms).",
   "QA:Le niveau monte quand j'allume ANALOG.|ANALOG ajoute une légère saturation du transfo d'entrée ; le gain est normalisé, mais sur un signal "
   "très chaud la couleur peut s'entendre comme un peu plus de densité. Corrigez avec GAIN si besoin.",
   "QA:STEREO LINK allumé ou éteint ?|Allumé (par défaut), les deux canaux sont compressés ensemble et l'image stéréo reste stable : idéal "
   "pour un bus. Éteint (« Dual Mono »), chaque canal est traité seul : utile pour deux sources différentes sur L et R.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('GAIN', '0 – 100 (déf. 40)', 'Gain de sortie après la cellule : 0,5 dB par graduation, 40 = gain unitaire (−20 à +30 dB). Sous 5, la sortie s\'éteint progressivement.'),
  ('PEAK REDUCTION', '0 – 100 (déf. 50)', 'Quantité de compression (gain du side-chain, 0,6 dB par graduation). À 0, la cellule ne travaille plus.'),
  ('COMPRESS / LIMIT', 'interrupteur', 'COMPRESS : ratio d\'environ 3:1, genou doux. LIMIT : une partie du signal d\'entrée est ajoutée au side-chain, le ratio monte vers ~10:1.'),
  ('CLASSIC / VINTAGE', 'interrupteur', 'VINTAGE : la sortie passe par un coupe-bas sous 100 Hz et un coupe-haut au-dessus de 10 kHz, très doux (3 dB/oct). Bascule sans clic.'),
  ('GR / OUT / IN / OFF', 'boutons', 'Mode du vumètre : réduction de gain, niveau de sortie, niveau d\'entrée (après CALIB), ou vumètre au repos. OUT et IN : 0 VU = +4 dBu = −18 dBFS.'),
  ('STEREO LINK', 'on / off (déf. on)', 'Une seule cellule pour les deux canaux (le plus fort des deux commande). Éteint : deux cellules indépendantes.'),
  ('ANALOG', 'on / off', 'Saturation très légère du transfo d\'entrée.'),
  ('CALIB', '−12 à +12 dB (déf. 0)', 'Trim d\'entrée compensé en sortie (voir § 3).'),
 ],
)
RM2A['EN'] = dict(
 sub="Tube optical leveler inspired by the LA-2A",
 cap="The RM2A panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RM2A</b> recreates the behaviour of an LA-2A-style tube optical compressor: two knobs, a VU meter, and a smooth, musical compression "
   "that follows the voice or instrument instead of squashing it. It is the classic tool to level a vocal, a bass or a bus without thinking about it.",
   "IMAGE",
   "At its heart is a model of the <b>T4 optical cell</b>: a light panel shines on a photoresistor, which attenuates the signal. The light follows "
   "the signal power (5 ms RMS detection), attack is about <b>10 ms</b>, and release happens <b>in two stages</b>: roughly 60 % of the gain "
   "reduction recovers in ~30 ms, the rest in <b>0.5 to 5 s</b> depending on the cell's \"memory\". The longer and deeper the compression, "
   "the slower the cell recovers, just like the real unit.",
   "<b>Signal flow</b>: input → CALIB → input transformer (ANALOG) → optical cell (feedback side-chain, taken after the cell) → GAIN → "
   "tube output stage (gentle 2nd and 3rd harmonics) → VINTAGE filters → CALIB compensation → 0 dBFS clipper.",
   "There is <b>no attack, release, ratio or threshold</b> to set: everything comes from the cell's behaviour. The ratio is about 3:1 in "
   "COMPRESS, with a very soft knee. Maximum reduction: 40 dB. Latency: zero.",
  ]),
  ('2. Installation', install_en('RM2A') + [PRESET_EN]),
  ('3. Calibration', [p % 'RM2A' if '%s' in p else p for p in CAL_EN] + [
   "Reference: <b>PEAK REDUCTION at 50</b>, COMPRESS mode, a sine at 0 VU (−18 dBFS RMS) gives <b>1 dB</b> of reduction (start of the knee). "
   "<b>GAIN at 40</b> = unity gain.",
  ]),
  ('4. Controls', ['TABLE']),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "<b>1.</b> Leave GAIN at 40 and the meter on <b>GR</b>. <b>2.</b> Raise <b>PEAK REDUCTION</b> until the needle drops 3 to 6 dB on loud "
   "passages. <b>3.</b> Switch the meter to <b>OUT</b> and raise <b>GAIN</b> to get back the original level (compare with REAPER's bypass button).",
   "Starting points (adjust by ear):",
   "BUL:<b>Vocals</b>: COMPRESS, 3 to 6 dB of reduction. The slow cell keeps the voice up front without pumping.",
   "BUL:<b>Bass</b>: LIMIT to hold the loud notes, 4 to 8 dB on the attacks.",
   "BUL:<b>Bus or group</b>: COMPRESS, STEREO LINK on, only 1 to 3 dB to \"glue\".",
   "BUL:<b>Colour</b>: ANALOG and VINTAGE on give a rounder, darker sound, even with little compression.",
   "If the compression feels slow at the start of a phrase, that is normal: it is the signature of an opto. For faster attacks, try RM3A "
   "(faster cell) or RM1176.",
  ]),
  ('7. FAQ', [
   "QA:Why does the needle come back slowly?|That is the optical cell's memory: after a long compression, the second part of the release can "
   "last up to 5 s. The sound stays natural because most of it comes back fast (~30 ms).",
   "QA:The level rises when I turn ANALOG on.|ANALOG adds a slight input-transformer saturation; gain is normalised, but on a very hot signal "
   "the colour can be heard as a bit more density. Correct with GAIN if needed.",
   "QA:STEREO LINK on or off?|On (default), both channels are compressed together and the stereo image stays stable: ideal for a bus. "
   "Off (\"Dual Mono\"), each channel is processed on its own: useful for two different sources on L and R.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('GAIN', '0 – 100 (def. 40)', 'Output gain after the cell: 0.5 dB per step, 40 = unity gain (−20 to +30 dB). Below 5, the output fades out.'),
  ('PEAK REDUCTION', '0 – 100 (def. 50)', 'Amount of compression (side-chain gain, 0.6 dB per step). At 0, the cell stops working.'),
  ('COMPRESS / LIMIT', 'switch', 'COMPRESS: ratio about 3:1, soft knee. LIMIT: part of the input signal is added to the side-chain, the ratio rises towards ~10:1.'),
  ('CLASSIC / VINTAGE', 'switch', 'VINTAGE: the output goes through a very gentle (3 dB/oct) low cut below 100 Hz and high cut above 10 kHz. Click-free switching.'),
  ('GR / OUT / IN / OFF', 'buttons', 'VU meter mode: gain reduction, output level, input level (after CALIB), or meter at rest. OUT and IN: 0 VU = +4 dBu = −18 dBFS.'),
  ('STEREO LINK', 'on / off (def. on)', 'A single cell for both channels (the louder one drives it). Off: two independent cells.'),
  ('ANALOG', 'on / off', 'Very slight input-transformer saturation.'),
  ('CALIB', '−12 to +12 dB (def. 0)', 'Input trim compensated at the output (see § 3).'),
 ],
)

# ---------------------------------------------------------------- RM3A
RM3A = dict(name='RM3A', img='rm3a_face.png', version='1.5')
RM3A['FR'] = dict(
 sub="Leveler optique à transistors inspiré du LA-3A",
 cap="La façade de RM3A (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RM3A</b> est le petit frère transistorisé de RM2A, inspiré du LA-3A : même principe de cellule optique, mais un circuit de commande "
   "plus rapide et un étage audio en classe A très propre. Il réagit plus vite sur les attaques tout en gardant le caractère doux d'un opto : "
   "parfait sur guitares, voix énergiques, caisse claire ou piano.",
   "IMAGE",
   "La <b>cellule optique</b> est la même que celle de RM2A, avec une détection RMS sur 2 ms, une attaque de <b>1,5 ms</b> ou moins, et un "
   "relâchement en deux temps : la moitié de la compression revient en ~60 ms, le reste en <b>0,5 à 5 s</b> selon la mémoire de la cellule.",
   "<b>Chaîne du signal</b> : entrée → CALIB → transfo d'entrée (ANALOG) → cellule optique (side-chain en contre-réaction, avec HF CONT. "
   "et MOD) → GAIN → étage classe A et transfos (très propre, légère présence de +0,5 dB vers 3 kHz) → filtres VINTAGE → compensation du "
   "CALIB → écrêteur 0 dBFS.",
   "Comme sur l'original, pas de réglage d'attaque, de relâchement, de ratio ni de seuil. Réduction maximale : 40 dB. Latence : zéro.",
  ]),
  ('2. Installation', install_fr('RM3A') + [PRESET_FR]),
  ('3. Calibration', [p % 'RM3A' if '%s' in p else p for p in CAL_FR] + [
   "Repère : <b>PEAK REDUCTION à 5</b>, mode COMPRESS, <b>MOD allumé</b> (réglage conseillé), une sinusoïde à 0 VU (−18 dBFS RMS) donne "
   "<b>1 dB</b> de réduction. <b>GAIN à 4</b> = gain unitaire.",
  ]),
  ('4. Réglages', ['TABLE']),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "<b>1.</b> Laissez GAIN à 4, MOD allumé et le vumètre sur <b>GR</b>. <b>2.</b> Montez <b>PEAK REDUCTION</b> jusqu'à 3 à 6 dB de "
   "réduction sur les passages forts. <b>3.</b> Passez sur <b>OUT</b> et compensez avec <b>GAIN</b> (5 dB par graduation : une demi-graduation "
   "= 2,5 dB).",
   "Points de départ (à ajuster à l'oreille) :",
   "BUL:<b>Guitare électrique ou acoustique</b> : COMPRESS, 3 à 5 dB, HF CONT. vers 3 à 5 pour que les attaques brillantes soient tenues.",
   "BUL:<b>Voix énergique</b> : COMPRESS, 4 à 8 dB ; montez HF CONT. si les « s » et les consonnes ressortent trop.",
   "BUL:<b>Caisse claire, percussions</b> : LIMIT et beaucoup de PEAK REDUCTION pour un son plus dense.",
   "BUL:<b>Compression plus légère</b> : éteignez MOD, le seuil remonte de 6 dB et la même position de PEAK REDUCTION compresse moins.",
  ]),
  ('7. Questions fréquentes', [
   "QA:HF CONT. change-t-il le timbre ?|Non : il agit seulement dans le side-chain. Il rend la cellule plus sensible aux aigus (plateau jusqu'à "
   "+10,5 dB vers 15 kHz, action au-dessus de ~1 kHz), donc ce sont les passages brillants qui sont plus compressés. Le signal audio n'est pas égalisé.",
   "QA:Quelle différence avec RM2A ?|RM3A est plus rapide (attaque ≤ 1,5 ms contre ~10 ms), plus propre (pas de lampe) et possède HF CONT. et MOD. "
   "RM2A est plus lent, plus rond, avec la couleur des lampes.",
   "QA:LIMIT ne change presque rien.|C'est normal : comme sur l'original, LIMIT n'augmente le ratio qu'en compression profonde. "
   "Montez PEAK REDUCTION pour l'entendre.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('GAIN', '0 – 10 (déf. 4)', 'Gain de sortie : 5 dB par graduation, 4 = gain unitaire (−20 à +30 dB). Sous 0,5, la sortie s\'éteint progressivement.'),
  ('PEAK REDUCTION', '0 – 10 (déf. 5)', 'Quantité de compression (6 dB de sensibilité du side-chain par graduation). À 0, la cellule ne travaille plus.'),
  ('COMPRESS / LIMIT', 'interrupteur', 'LIMIT : ratio plus élevé, surtout sensible en compression profonde.'),
  ('CLASSIC / VINTAGE', 'interrupteur', 'VINTAGE : coupe-bas sous 100 Hz et coupe-haut au-dessus de 10 kHz très doux (3 dB/oct) en sortie.'),
  ('GR / OUT / IN / OFF', 'boutons', 'Mode du vumètre : réduction de gain, sortie, entrée (après CALIB), ou repos. OUT et IN : 0 VU = +4 dBu = −18 dBFS.'),
  ('STEREO LINK', 'on / off (déf. on)', 'Une seule cellule pour les deux canaux. Éteint : deux cellules indépendantes.'),
  ('ANALOG', 'on / off', 'Saturation très légère du transfo d\'entrée.'),
  ('MOD', 'on / off (déf. on)', 'Abaisse le seuil de 6 dB : plus de compression possible. Éteint : compression plus légère pour la même position de PEAK REDUCTION.'),
  ('CALIB', '−12 à +12 dB (déf. 0)', 'Trim d\'entrée compensé en sortie (voir § 3).'),
  ('HF CONT.', 'FLAT – 10 (déf. FLAT)', 'Contour d\'aigus dans le side-chain : rend la compression plus sensible aux aigus. N\'égalise pas le son.'),
 ],
)
RM3A['EN'] = dict(
 sub="Solid-state optical leveler inspired by the LA-3A",
 cap="The RM3A panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RM3A</b> is the solid-state little brother of RM2A, inspired by the LA-3A: same optical-cell principle, but a faster driver circuit and "
   "a very clean class A audio stage. It reacts faster on attacks while keeping the smooth character of an opto: perfect on guitars, energetic "
   "vocals, snare or piano.",
   "IMAGE",
   "The <b>optical cell</b> is the same as in RM2A, with 2 ms RMS detection, an attack of <b>1.5 ms</b> or less, and a two-stage release: half "
   "of the reduction recovers in ~60 ms, the rest in <b>0.5 to 5 s</b> depending on the cell's memory.",
   "<b>Signal flow</b>: input → CALIB → input transformer (ANALOG) → optical cell (feedback side-chain, with HF CONT. and MOD) → GAIN → "
   "class A stage and transformers (very clean, slight +0.5 dB presence around 3 kHz) → VINTAGE filters → CALIB compensation → 0 dBFS clipper.",
   "As on the original, there is no attack, release, ratio or threshold control. Maximum reduction: 40 dB. Latency: zero.",
  ]),
  ('2. Installation', install_en('RM3A') + [PRESET_EN]),
  ('3. Calibration', [p % 'RM3A' if '%s' in p else p for p in CAL_EN] + [
   "Reference: <b>PEAK REDUCTION at 5</b>, COMPRESS mode, <b>MOD on</b> (recommended setting), a sine at 0 VU (−18 dBFS RMS) gives "
   "<b>1 dB</b> of reduction. <b>GAIN at 4</b> = unity gain.",
  ]),
  ('4. Controls', ['TABLE']),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "<b>1.</b> Leave GAIN at 4, MOD on and the meter on <b>GR</b>. <b>2.</b> Raise <b>PEAK REDUCTION</b> to 3 to 6 dB of reduction on loud "
   "passages. <b>3.</b> Switch to <b>OUT</b> and make up with <b>GAIN</b> (5 dB per step: half a step = 2.5 dB).",
   "Starting points (adjust by ear):",
   "BUL:<b>Electric or acoustic guitar</b>: COMPRESS, 3 to 5 dB, HF CONT. around 3 to 5 so bright attacks are held.",
   "BUL:<b>Energetic vocals</b>: COMPRESS, 4 to 8 dB; raise HF CONT. if the \"s\" sounds and consonants stick out.",
   "BUL:<b>Snare, percussion</b>: LIMIT and plenty of PEAK REDUCTION for a denser sound.",
   "BUL:<b>Lighter compression</b>: turn MOD off, the threshold rises by 6 dB and the same PEAK REDUCTION position compresses less.",
  ]),
  ('7. FAQ', [
   "QA:Does HF CONT. change the tone?|No: it only acts in the side-chain. It makes the cell more sensitive to highs (shelf up to +10.5 dB "
   "around 15 kHz, acting above ~1 kHz), so bright passages get more compression. The audio signal is not equalised.",
   "QA:What is the difference with RM2A?|RM3A is faster (attack ≤ 1.5 ms versus ~10 ms), cleaner (no tube) and has HF CONT. and MOD. "
   "RM2A is slower and rounder, with tube colour.",
   "QA:LIMIT hardly changes anything.|That is normal: as on the original, LIMIT only raises the ratio in deep compression. "
   "Raise PEAK REDUCTION to hear it.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('GAIN', '0 – 10 (def. 4)', 'Output gain: 5 dB per step, 4 = unity gain (−20 to +30 dB). Below 0.5, the output fades out.'),
  ('PEAK REDUCTION', '0 – 10 (def. 5)', 'Amount of compression (6 dB of side-chain sensitivity per step). At 0, the cell stops working.'),
  ('COMPRESS / LIMIT', 'switch', 'LIMIT: higher ratio, mostly noticeable in deep compression.'),
  ('CLASSIC / VINTAGE', 'switch', 'VINTAGE: very gentle (3 dB/oct) low cut below 100 Hz and high cut above 10 kHz at the output.'),
  ('GR / OUT / IN / OFF', 'buttons', 'VU meter mode: gain reduction, output, input (after CALIB), or rest. OUT and IN: 0 VU = +4 dBu = −18 dBFS.'),
  ('STEREO LINK', 'on / off (def. on)', 'A single cell for both channels. Off: two independent cells.'),
  ('ANALOG', 'on / off', 'Very slight input-transformer saturation.'),
  ('MOD', 'on / off (def. on)', 'Lowers the threshold by 6 dB: more compression available. Off: lighter compression for the same PEAK REDUCTION position.'),
  ('CALIB', '−12 to +12 dB (def. 0)', 'Input trim compensated at the output (see § 3).'),
  ('HF CONT.', 'FLAT – 10 (def. FLAT)', 'High-frequency contour in the side-chain: makes compression more sensitive to highs. Does not EQ the sound.'),
 ],
)

# ---------------------------------------------------------------- RM160A
RM160A = dict(name='RM160A', img='rm160a_face.png', version='1.5')
RM160A['FR'] = dict(
 sub="Compresseur / limiteur VCA à RMS vrai inspiré du dbx 160A",
 cap="La façade de RM160A (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RM160A</b> s'inspire du dbx 160A, le compresseur VCA réputé pour sa simplicité et son punch : trois potards (seuil, ratio, gain de "
   "sortie), le genou doux <b>OverEasy</b>, et des afficheurs à LED. Il excelle sur la batterie (grosse caisse, caisse claire), la basse et "
   "tout ce qui demande une compression ferme et prévisible.",
   "IMAGE",
   "<b>Détection True RMS</b> en anticipation (feedforward) : le détecteur mesure la puissance moyenne du signal d'entrée avec une "
   "constante unique de 34,7 ms. Il n'y a donc <b>pas de réglage d'attaque ni de relâchement</b> : les temps dépendent du programme, comme "
   "sur l'original. L'attaque est d'environ 16 ms pour 10 dB de réduction, 7 ms pour 20 dB et 3 ms pour 30 dB ; le relâchement se fait à "
   "vitesse constante de <b>125 dB/s</b> (1 dB en 8 ms, 10 dB en 80 ms).",
   "<b>Chaîne du signal</b> : entrée → CALIB → étage d'entrée (ANALOG) → détecteur True RMS → VCA (seuil, ratio, genou) → OUTPUT GAIN → "
   "compensation du CALIB → écrêteur 0 dBFS. Jusqu'à 60 dB de réduction. Latence : zéro.",
  ]),
  ('2. Installation', install_fr('RM160A') + [PRESET_FR]),
  ('3. Calibration', [p % 'RM160A' if '%s' in p else p for p in CAL_FR] + [
   "Le <b>seuil est gradué en dBu</b> comme sur l'appareil (−40 à +20 dBu) : un seuil de +4 dBu correspond à un signal de −18 dBFS RMS. "
   "L'afficheur LEVEL suit la même règle : <b>0 = +4 dBu = −18 dBFS</b>.",
  ]),
  ('4. Réglages', ['TABLE']),
  ('5. Afficheurs', [
   "BUL:<b>BELOW / OVEREASY / ABOVE</b> : trois LED indiquent où se trouve le signal par rapport au seuil. Vert = sous le seuil (pas de "
   "compression), orange = dans la zone OverEasy (compression progressive), rouge = au-dessus (ratio complet).",
   "BUL:<b>LEVEL</b> (19 LED) : niveau RMS d'entrée ou de sortie selon le bouton <b>DISPLAY</b>, de −40 à +20 (0 = −18 dBFS RMS).",
   "BUL:<b>GAIN RED.</b> (12 LED) : réduction de gain de 1 à 40 dB, avec un court maintien pour bien lire les crêtes.",
  ]),
  ('6. Souris et clavier', None),
  ('7. Bien démarrer', [
   "<b>1.</b> Choisissez le ratio (4:1 par défaut). <b>2.</b> Baissez <b>THRESHOLD</b> jusqu'à ce que la LED <b>ABOVE</b> s'allume sur les "
   "coups forts et que GAIN RED. montre la réduction voulue. <b>3.</b> Compensez avec <b>OUTPUT GAIN</b>, en comparant avec BYPASS.",
   "Points de départ (à ajuster à l'oreille) :",
   "BUL:<b>Grosse caisse, caisse claire</b> : 4:1 à 6:1, OverEasy éteint (HARD KNEE) pour plus d'attaque, 4 à 8 dB de réduction.",
   "BUL:<b>Basse</b> : 3:1 à 4:1, OverEasy allumé, seuil réglé pour que la LED orange s'allume la plupart du temps.",
   "BUL:<b>Limiteur</b> : ratio sur <b>inf</b>, seuil juste au-dessus du niveau moyen : le niveau ne dépasse pratiquement plus le seuil.",
   "BUL:<b>Effet</b> : les ratios <b>négatifs</b> (−5:1 à −1:1) font baisser la sortie quand l'entrée monte : les coups forts passent "
   "derrière les plus faibles. Idéal pour aplatir une prise de salle ou créer un effet de « respiration ».",
  ]),
  ('8. Questions fréquentes', [
   "QA:Pourquoi n'y a-t-il pas de réglage d'attaque et de relâchement ?|C'est le principe du dbx 160A : le détecteur RMS adapte les temps au "
   "programme. Les transitoires très courts passent un peu avant d'être compressés, ce qui donne ce punch caractéristique.",
   "QA:BYPASS ou bouton de contournement de REAPER ?|Les deux laissent passer le signal sans traitement. BYPASS est sur la façade et "
   "automatisable avec le reste ; il contourne aussi le CALIB.",
   "QA:LINK allumé ou éteint ?|Allumé (par défaut), les puissances des deux canaux sont additionnées et une seule réduction de gain est "
   "appliquée : l'image stéréo reste stable. Éteint, chaque canal est compressé séparément.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('THRESHOLD', '−40 à +20 dBu (déf. 0)', 'Seuil de compression, en dBu RMS (+4 dBu = −18 dBFS). En OverEasy, c\'est le milieu de la zone de genou.'),
  ('COMPRESSION RATIO', '1:1 → inf → −1:1 (déf. 4:1)', 'Ratio continu : 1:1, 2:1, 3:1, 4:1, 6:1, 10:1, inf (limiteur), puis ratios négatifs −5:1, −2:1, −1:1 (la sortie baisse quand l\'entrée monte).'),
  ('OUTPUT GAIN', '−20 à +20 dB (déf. 0)', 'Gain de sortie après la VCA.'),
  ('OVEREASY', 'on / off (déf. on)', 'Allumé : genou doux de 16 dB centré sur le seuil. Éteint : genou franc (HARD KNEE), le ratio s\'applique d\'un coup au seuil.'),
  ('BYPASS', 'on / off', 'Contournement : le signal passe intact (CALIB compris).'),
  ('LINK', 'on / off (déf. on)', 'Liaison stéréo par somme des puissances RMS. Éteint : deux canaux indépendants.'),
  ('DISPLAY', 'INPUT / OUTPUT', 'Choix du niveau affiché par les LED LEVEL (entrée après CALIB, ou sortie).'),
  ('ANALOG', 'on / off', 'Légère saturation de l\'étage d\'entrée.'),
  ('CALIB', '−12 à +12 dB (déf. 0)', 'Trim d\'entrée compensé en sortie (voir § 3).'),
 ],
)
RM160A['EN'] = dict(
 sub="True RMS VCA compressor / limiter inspired by the dbx 160A",
 cap="The RM160A panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RM160A</b> is inspired by the dbx 160A, the VCA compressor famous for its simplicity and punch: three knobs (threshold, ratio, output "
   "gain), the <b>OverEasy</b> soft knee, and LED displays. It excels on drums (kick, snare), bass and anything that needs firm, predictable "
   "compression.",
   "IMAGE",
   "<b>True RMS detection</b>, feedforward: the detector measures the average power of the input signal with a single 34.7 ms time constant. "
   "So there is <b>no attack or release control</b>: timings depend on the programme, as on the original. Attack is about 16 ms for 10 dB of "
   "reduction, 7 ms for 20 dB and 3 ms for 30 dB; release runs at a constant <b>125 dB/s</b> (1 dB in 8 ms, 10 dB in 80 ms).",
   "<b>Signal flow</b>: input → CALIB → input stage (ANALOG) → True RMS detector → VCA (threshold, ratio, knee) → OUTPUT GAIN → CALIB "
   "compensation → 0 dBFS clipper. Up to 60 dB of reduction. Latency: zero.",
  ]),
  ('2. Installation', install_en('RM160A') + [PRESET_EN]),
  ('3. Calibration', [p % 'RM160A' if '%s' in p else p for p in CAL_EN] + [
   "The <b>threshold is scaled in dBu</b> like the hardware (−40 to +20 dBu): a +4 dBu threshold matches a −18 dBFS RMS signal. "
   "The LEVEL display follows the same rule: <b>0 = +4 dBu = −18 dBFS</b>.",
  ]),
  ('4. Controls', ['TABLE']),
  ('5. Displays', [
   "BUL:<b>BELOW / OVEREASY / ABOVE</b>: three LEDs show where the signal sits relative to the threshold. Green = below (no compression), "
   "amber = inside the OverEasy zone (gradual compression), red = above (full ratio).",
   "BUL:<b>LEVEL</b> (19 LEDs): input or output RMS level depending on the <b>DISPLAY</b> button, from −40 to +20 (0 = −18 dBFS RMS).",
   "BUL:<b>GAIN RED.</b> (12 LEDs): gain reduction from 1 to 40 dB, with a short hold to read the peaks.",
  ]),
  ('6. Mouse and keyboard', None),
  ('7. Getting started', [
   "<b>1.</b> Choose the ratio (4:1 by default). <b>2.</b> Lower <b>THRESHOLD</b> until the <b>ABOVE</b> LED lights on the loud hits and "
   "GAIN RED. shows the reduction you want. <b>3.</b> Make up with <b>OUTPUT GAIN</b>, comparing with BYPASS.",
   "Starting points (adjust by ear):",
   "BUL:<b>Kick, snare</b>: 4:1 to 6:1, OverEasy off (HARD KNEE) for more attack, 4 to 8 dB of reduction.",
   "BUL:<b>Bass</b>: 3:1 to 4:1, OverEasy on, threshold set so the amber LED is lit most of the time.",
   "BUL:<b>Limiter</b>: ratio on <b>inf</b>, threshold just above the average level: the level practically stops going past the threshold.",
   "BUL:<b>Effect</b>: <b>negative</b> ratios (−5:1 to −1:1) lower the output as the input rises: loud hits drop behind the quieter ones. "
   "Great to flatten a room mic or create a \"breathing\" effect.",
  ]),
  ('8. FAQ', [
   "QA:Why is there no attack and release control?|That is the dbx 160A principle: the RMS detector adapts the timings to the programme. "
   "Very short transients slip through a little before being compressed, which gives that typical punch.",
   "QA:BYPASS or REAPER's bypass button?|Both let the signal through untouched. BYPASS sits on the panel and can be automated with the rest; "
   "it also bypasses CALIB.",
   "QA:LINK on or off?|On (default), the powers of both channels are summed and a single gain reduction is applied: the stereo image stays "
   "stable. Off, each channel is compressed separately.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('THRESHOLD', '−40 to +20 dBu (def. 0)', 'Compression threshold, in dBu RMS (+4 dBu = −18 dBFS). With OverEasy, it is the middle of the knee zone.'),
  ('COMPRESSION RATIO', '1:1 → inf → −1:1 (def. 4:1)', 'Continuous ratio: 1:1, 2:1, 3:1, 4:1, 6:1, 10:1, inf (limiter), then negative ratios −5:1, −2:1, −1:1 (output drops as input rises).'),
  ('OUTPUT GAIN', '−20 to +20 dB (def. 0)', 'Output gain after the VCA.'),
  ('OVEREASY', 'on / off (def. on)', 'On: 16 dB soft knee centred on the threshold. Off: hard knee, the ratio kicks in at once at the threshold.'),
  ('BYPASS', 'on / off', 'Bypass: the signal passes untouched (CALIB included).'),
  ('LINK', 'on / off (def. on)', 'Stereo link by RMS power summing. Off: two independent channels.'),
  ('DISPLAY', 'INPUT / OUTPUT', 'Selects the level shown by the LEVEL LEDs (input after CALIB, or output).'),
  ('ANALOG', 'on / off', 'Slight input-stage saturation.'),
  ('CALIB', '−12 to +12 dB (def. 0)', 'Input trim compensated at the output (see § 3).'),
 ],
)

KB = {
 'RM2A': ("Réglages saisissables : GAIN, PEAK REDUCTION, CALIB.", "Typable controls: GAIN, PEAK REDUCTION, CALIB."),
 'RM3A': ("Réglages saisissables : GAIN, PEAK REDUCTION, CALIB, HF CONT. (<b>off</b> = FLAT).",
          "Typable controls: GAIN, PEAK REDUCTION, CALIB, HF CONT. (<b>off</b> = FLAT)."),
 'RM160A': ("Réglages saisissables : THRESHOLD, COMPRESSION RATIO, OUTPUT GAIN, CALIB. Pour le ratio, tapez le chiffre du ratio : <b>4</b> = 4:1, "
            "<b>inf</b> = infini, <b>-2</b> = −2:1.",
            "Typable controls: THRESHOLD, COMPRESSION RATIO, OUTPUT GAIN, CALIB. For the ratio, type the ratio number: <b>4</b> = 4:1, "
            "<b>inf</b> = infinity, <b>-2</b> = −2:1."),
}
TM = {
 'RM2A': ("LA-2A est une marque d'Universal Audio, Inc.", "LA-2A is a trademark of Universal Audio, Inc."),
 'RM3A': ("LA-3A est une marque d'Universal Audio, Inc.", "LA-3A is a trademark of Universal Audio, Inc."),
 'RM160A': ("dbx et OverEasy sont des marques de Harman International.", "dbx and OverEasy are trademarks of Harman International."),
}

st_body = ParagraphStyle('b', fontName='DV', fontSize=8.8, leading=12, spaceAfter=3, textColor=DARK)
st_h = ParagraphStyle('h', fontName='DVB', fontSize=13, leading=17, spaceBefore=8, spaceAfter=4, textColor=TEAL, keepWithNext=1)
st_bul = ParagraphStyle('u', parent=st_body, leftIndent=14, bulletIndent=4, spaceAfter=2)
st_cell = ParagraphStyle('c', fontName='DV', fontSize=8.5, leading=11, textColor=DARK)
st_cellb = ParagraphStyle('cb', fontName='DVB', fontSize=8.5, leading=11, textColor=DARK)
st_q = ParagraphStyle('q', fontName='DVB', fontSize=9.5, leading=13, spaceBefore=3, textColor=DARK, keepWithNext=1)
st_cap = ParagraphStyle('cap', fontName='DV', fontSize=7.5, textColor=GREY, spaceAfter=6)
st_tm = ParagraphStyle('tm', fontName='DV', fontSize=7, leading=9, textColor=GREY, spaceBefore=10)

def tbl(head, rows, widths):
    data = [[Paragraph(h, st_cellb) for h in head]] + [[Paragraph(c, st_cellb if i == 0 else st_cell) for i, c in enumerate(r)] for r in rows]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), ACC), ('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#c9ccd1')),
                           ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f2f4f6')]),
                           ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3)]))
    return t

def build(P, lang):
    n = P['name']; L = P[lang]; fr = lang == 'FR'
    folder = os.path.join(HERE, n)
    fname = '%s_manuel_FR.pdf' % n if fr else '%s_manual_EN.pdf' % n
    other = ('English version', MAN + '%s/%s_manual_EN.pdf' % (n, n)) if fr else ('Version française', MAN + '%s/%s_manuel_FR.pdf' % (n, n))
    foot = 'ReNo Mellow - %s %s - %s' % (n, P['version'], 'manuel' if fr else 'manual')
    img = os.path.join(folder, P['img']); iw, ih = PILImage.open(img).size
    def deco(c, d):
        c.saveState(); c.setFillColor(ACC); c.rect(0, A4[1] - 6*mm, A4[0], 6*mm, fill=1, stroke=0)
        c.setFont('DV', 8); c.setFillColor(GREY); c.drawString(18*mm, 10*mm, foot)
        c.drawRightString(A4[0] - 18*mm, 10*mm, str(d.page)); c.restoreState()
    doc = BaseDocTemplate(os.path.join(folder, fname), pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=15*mm,
                          bottomMargin=16*mm, title=n, author='ReNo Mellow')
    W = A4[0] - 36*mm
    doc.addPageTemplates([PageTemplate(frames=[Frame(18*mm, 16*mm, W, A4[1] - 31*mm, id='f')], onPage=deco)])
    s = [Paragraph('ReNo Mellow', ParagraphStyle('k', fontName='DVB', fontSize=10, textColor=GREY)),
         Paragraph(n, ParagraphStyle('t', fontName='DVB', fontSize=24, leading=28, textColor=DARK)),
         Paragraph(L['sub'], ParagraphStyle('s', fontName='DV', fontSize=12, leading=16, textColor=GREY, spaceAfter=4)),
         Paragraph('Version %s &nbsp;·&nbsp; <link href="%s" color="#2a9d8f">%s</link>' % (P['version'], other[1], other[0]),
                   ParagraphStyle('v', fontName='DV', fontSize=9, textColor=GREY, spaceAfter=6))]
    for title, paras in L['S']:
        if paras is None:
            paras, rows2 = (ui_fr if fr else ui_en)(KB[n][0 if fr else 1])
        s.append(Paragraph(title, st_h))
        for p in paras:
            if p == 'IMAGE':
                w = W if iw / ih > 3 else W * 0.88
                w = min(w, 115*mm * iw / ih)
                s.append(Image(img, width=w, height=w * ih / iw)); s.append(Paragraph(L['cap'], st_cap))
            elif p == 'PB': s.append(PageBreak())
            elif p.startswith('IMG:'):   # image supplémentaire : IMG:fichier|légende (RMRack)
                f2, c2 = p[4:].split('|', 1); p2 = os.path.join(folder, f2); w2, h2 = PILImage.open(p2).size
                s.append(Image(p2, width=W, height=W * h2 / w2)); s.append(Paragraph(c2, st_cap))
            elif p.startswith('TAB:'):   # tableau nommé : L[clé] (RMRack)
                s.append(tbl(L['hd'], L[p[4:]], [40*mm, 42*mm, W - 82*mm])); s.append(Spacer(1, 4))
            elif p == 'TABLE': s.append(tbl(L['hd'], L['rows'], [34*mm, 34*mm, W - 68*mm])); s.append(Spacer(1, 4))
            elif p == 'TABLE3': s.append(tbl(L['hd3'], L['rows3'], [24*mm, 26*mm, W - 50*mm])); s.append(Spacer(1, 4))
            elif p == 'TABLE5': s.append(tbl(L['hd5'], L['rows5'], [30*mm, W - 30*mm])); s.append(Spacer(1, 4))
            elif p == 'TABLE4': s.append(tbl(L['hd4'], L['rows4'], [34*mm, 40*mm, W - 74*mm])); s.append(Spacer(1, 4))
            elif p == 'TABLE2':
                s.append(tbl(('Geste', 'Effet') if fr else ('Action', 'Effect'), rows2, [52*mm, W - 52*mm])); s.append(Spacer(1, 4))
            elif p.startswith('BUL:'): s.append(Paragraph(p[4:], st_bul, bulletText='•'))
            elif p.startswith('QA:'):
                q, a = p[3:].split('|', 1); s.append(Paragraph(q, st_q)); s.append(Paragraph(a, st_body))
            else: s.append(Paragraph(p, st_body))
    tm = TM[n][0 if fr else 1]
    if not tm:
        s.append(Paragraph('Plug-in gratuit, ReNo Mellow.' if fr else 'Free plug-in, ReNo Mellow.', st_tm)); doc.build(s)
        return os.path.join(folder, fname)
    s.append(Paragraph(('%s ReNo Mellow n\'est pas affilié à cette société ; le nom est cité seulement pour décrire l\'appareil qui a inspiré '
                        'le plug-in, développé à partir de mesures et de documentation publique. Plug-in gratuit, ReNo Mellow.') % tm if fr else
                       ('%s ReNo Mellow is not affiliated with this company; the name is only used to describe the unit that inspired the '
                        'plug-in, developed from measurements and public documentation. Free plug-in, ReNo Mellow.') % tm, st_tm))
    doc.build(s)
    return os.path.join(folder, fname)

if __name__ == '__main__':
    for P in (RM2A, RM3A, RM160A):
        for lang in ('FR', 'EN'): print(build(P, lang))
