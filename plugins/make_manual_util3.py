# Manuels RMdelta et RMprobe (FR / EN)
# python3 make_manual_util3.py (dans plugins/) ; mise en page et textes communs de make_manual_dyn.py
from make_manual_dyn import KB, TM, build
from make_manual_eqcol1 import inst

PRE_FR = "Pas de presets d'usine : le bouton <b>+</b> de la fenêtre d'effet enregistre vos réglages."
PRE_EN = "No factory presets: the <b>+</b> button of the FX window saves your own settings."

DL = dict(name='RMdelta', img='rmdelta_face.png', version='1.0')
DL['FR'] = dict(
 sub="Mesure du gain avant / après une chaîne d'effets",
 cap="La façade de RMdelta sur OUT (rendu par le code du plug-in, couleur verte) : l'effet réduit le niveau de 6,4 dB.",
 S=[
  ('1. Présentation', [
   "<b>RMdelta</b> montre ce qu'un effet, ou plusieurs effets à la suite, fait au niveau du son : la réduction d'un compresseur ou d'un "
   "gate, l'augmentation d'un expandeur. Il fonctionne avec <b>n'importe quel plug-in</b>, même s'il n'a pas d'aiguille, car il compare "
   "le son avant et après. <b>Latence nulle</b>, le son n'est pas modifié.",
   "IMAGE",
   "<b>Lecture</b> : 0 est au centre. À gauche, le niveau baisse ; à droite, il monte. À côté, l'historique des 6 dernières secondes. "
   "Dessous : le gain du moment, la plus forte réduction (MAX CUT) et la plus forte augmentation (MAX BOOST).",
  ]),
  ('2. Installation', inst('FR', 'RMdelta', 'Utility', PRE_FR)),
  ('3. Mise en place', [
   "<b>1.</b> Insérez un RMdelta <b>avant</b> les effets à mesurer et laissez-le sur <b>IN</b>. <b>2.</b> Insérez-en un second <b>après</b> "
   "ces effets et mettez-le sur <b>OUT</b>. <b>3.</b> Donnez le même numéro de <b>PAIR</b> aux deux. <b>4.</b> Pendant que l'effet ne travaille "
   "pas (son faible, sous le seuil), cliquez sur <b>ZERO</b>.",
   "BUL:Les deux instances doivent être sur <b>la même piste</b>.",
   "BUL:<b>16 paires</b> sont disponibles, partagées par tout le projet. Un clic sur le numéro ouvre un menu qui montre celles déjà utilisées. "
   "Si vous dupliquez une piste, changez le numéro de paire de la copie : un message rouge vous prévient.",
  ]),
  ('4. Réglages', ['TABLE']),
  ('5. Le bouton ZERO et le make-up', [
   "Un compresseur remonte souvent le son après l'avoir réduit (make-up). RMdelta mesure la différence totale : 6 dB de réduction compensés par "
   "6 dB de make-up donneraient 0. <b>ZERO</b> mesure ce gain fixe sur les dernières 0,4 seconde et le retire de la lecture. "
   "Cliquez-le quand l'effet est au repos, et recommencez si vous changez le make-up.",
  ]),
  ('6. Précision', [
   "BUL:<b>Latence</b> : si les effets retardent le son, RMdelta mesure ce retard et recale les deux signaux tout seul (AUTO)."
   "",
   "BUL:<b>Très précis</b> autour d'un compresseur, d'un limiteur ou d'un gate.",
   "BUL:<b>Plus approximatif</b> avec un égaliseur ou une saturation entre les deux ; pas adapté à une réverbe ou un delay.",
  ]),
  ('7. Dans la piste et la table de mixage', [
   "Clic droit sur l'effet &gt; <b>Show in track controls</b> ou <b>Show in mixer</b> : l'instance OUT affiche la valeur et une barre. "
   "La réduction est aussi transmise à REAPER, comme celle d'un compresseur natif.",
  ]),
  ('8. Souris et clavier', None),
  ('9. Questions fréquentes', [
   "QA:« No IN on pair… » s'affiche.|L'instance IN manque, est désactivée, ou n'a pas le même numéro de paire.",
   "QA:L'aiguille s'agite sans raison.|Laissez LATENCY sur AUTO et jouez un son varié pendant une seconde ; une note tenue ne suffit pas à mesurer le retard.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('ROLE', 'IN / OUT (déf. IN)', 'Point de mesure avant ou après les effets.'),
  ('PAIR', '1 à 16 (déf. 1)', 'Relie un IN et un OUT.'),
  ('SCALE', '10 / 20 / 40 dB (déf. 20)', 'Étendue du cadran et de l\'historique.'),
  ('SPEED', 'FAST / MED / SLOW (déf. MED)', 'Rapidité de l\'aiguille.'),
  ('MAKE-UP', '−60 à +60 dB (déf. 0)', 'Gain fixe retiré de la lecture.'),
  ('ZERO', 'bouton', 'Mesure le make-up et le règle (§ 5).'),
  ('LATENCY', 'AUTO / HOLD (déf. AUTO)', 'Retard entre IN et OUT, mesuré ou figé.'),
  ('RESET', 'bouton', 'Efface MAX CUT et MAX BOOST.'),
 ],
)
DL['EN'] = dict(
 sub="Gain meter before / after an FX chain",
 cap="The RMdelta panel on OUT (rendered from the plug-in code, green colour): the effect reduces the level by 6.4 dB.",
 S=[
  ('1. Overview', [
   "<b>RMdelta</b> shows what one effect, or several effects in a row, do to the level of the sound: the reduction of a compressor or a gate, "
   "the increase of an expander. It works with <b>any plug-in</b>, even one without a meter, because it compares the sound before and "
   "after. <b>Zero latency</b>, the sound is not changed.",
   "IMAGE",
   "<b>Reading</b>: 0 is in the centre. To the left the level goes down, to the right it goes up. Next to it, the history of the last 6 seconds. "
   "Below: the current gain, the largest reduction (MAX CUT) and the largest increase (MAX BOOST).",
  ]),
  ('2. Installation', inst('EN', 'RMdelta', 'Utility', PRE_EN)),
  ('3. Setting it up', [
   "<b>1.</b> Insert one RMdelta <b>before</b> the effects to measure and leave it on <b>IN</b>. <b>2.</b> Insert a second one <b>after</b> "
   "them and set it to <b>OUT</b>. <b>3.</b> Give both the same <b>PAIR</b> number. <b>4.</b> While the effect is not working "
   "(quiet sound, under the threshold), click <b>ZERO</b>.",
   "BUL:Both instances must be on <b>the same track</b>.",
   "BUL:<b>16 pairs</b> are available, shared by the whole project. Click the number for a menu showing the ones already used. "
   "If you duplicate a track, change the pair number of the copy: a red message warns you.",
  ]),
  ('4. Controls', ['TABLE']),
  ('5. The ZERO button and make-up gain', [
   "A compressor often turns the sound back up after reducing it (make-up). RMdelta measures the total difference: 6 dB of reduction with "
   "6 dB of make-up would read 0. <b>ZERO</b> measures this fixed gain over the last 0.4 second and removes it from the reading. "
   "Click it while the effect is at rest, and again whenever you change the make-up.",
  ]),
  ('6. Accuracy', [
   "BUL:<b>Latency</b>: if the effects delay the sound, RMdelta measures the delay and realigns both signals by itself (AUTO). It needs "
   "about one second of sound.",
   "BUL:<b>Very accurate</b> around a compressor, limiter or gate.",
   "BUL:<b>Less accurate</b> with an equaliser or saturation in between; not suited to a reverb or delay.",
  ]),
  ('7. In the track and mixer panels', [
   "Right-click the effect &gt; <b>Show in track controls</b> or <b>Show in mixer</b>: the OUT instance shows the value and a bar. "
   "The reduction is also reported to REAPER, like that of a native compressor.",
  ]),
  ('8. Mouse and keyboard', None),
  ('9. Frequently asked questions', [
   "QA:“No IN on pair…” is displayed.|The IN instance is missing, bypassed, or has another pair number.",
   "QA:The needle moves for no reason.|Leave LATENCY on AUTO and play a varied sound for one second; a held note is not enough to measure the delay.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('ROLE', 'IN / OUT (def. IN)', 'Measuring point before or after the effects.'),
  ('PAIR', '1 to 16 (def. 1)', 'Links an IN and an OUT.'),
  ('SCALE', '10 / 20 / 40 dB (def. 20)', 'Span of the dial and history.'),
  ('SPEED', 'FAST / MED / SLOW (def. MED)', 'Needle speed.'),
  ('MAKE-UP', '−60 to +60 dB (def. 0)', 'Fixed gain removed from the reading.'),
  ('ZERO', 'button', 'Measures and sets the make-up (§ 5).'),
  ('LATENCY', 'AUTO / HOLD (def. AUTO)', 'Delay between IN and OUT, measured or frozen.'),
  ('RESET', 'button', 'Clears MAX CUT and MAX BOOST.'),
 ],
)

PR = dict(name='RMprobe', img='rmprobe_face.png', version='1.0')
PR['FR'] = dict(
 sub="Sonde de mesure : spectre, crêtes et VU-mètre",
 cap="La façade de RMprobe (rendu par le code du plug-in, couleur verte) : vue M / S, comparée à une autre sonde placée avant un égaliseur.",
 S=[
  ('1. Présentation', [
   "<b>RMprobe</b> se place n'importe où dans une chaîne d'effets et montre le son à cet endroit : analyseur de spectre, crêtes et VU-mètre. "
   "Plusieurs sondes peuvent se comparer entre elles, par exemple avant et après un égaliseur. <b>Latence nulle</b> ; le son n'est modifié que "
   "pendant l'écoute d'une zone (§ 5).",
   "IMAGE",
  ]),
  ('2. Installation', inst('FR', 'RMprobe', 'Utility', PRE_FR)),
  ('3. Réglages', ['TABLE']),
  ('4. Le spectre', [
   "BUL:<b>Pente de 3 dB par octave</b> : un bruit rose s'affiche à plat. Un mixage équilibré donne donc une courbe assez régulière, facile à lire.",
   "BUL:<b>VIEW</b> : <b>L + R</b> = une courbe combinée ; <b>L / R</b> = gauche et droite ; <b>M / S</b> = centre (mid) et côtés (side), en deux couleurs. "
   "Un son parfaitement mono n'affiche rien en side.",
   "BUL:<b>SMOOTH</b> arrondit les courbes. Une fréquence isolée s'étale alors et paraît plus basse : pour lire un niveau précis, choisissez OFF.",
   "BUL:<b>TOP et RANGE</b> cadrent l'échelle : TOP est la valeur du haut (jusqu'à +20 dBFS), RANGE la hauteur affichée. "
   "Le bas peut descendre à −140 dBFS. La molette sur le spectre fait défiler l'échelle.",
   "BUL:<b>Pointeur</b> : fréquence, note et niveau sous la souris.",
  ]),
  ('5. Écouter une zone du spectre', [
   "Maintenez <b>Ctrl + clic</b> (Cmd + clic sur Mac) sur le spectre : vous n'entendez plus que la zone sous le pointeur. Glissez pour la déplacer, relâchez "
   "pour retrouver le son normal. <b>Ctrl + molette</b> resserre (vers le haut) ou élargit (vers le bas) la zone, de 1/6 d'octave à 4 octaves.",
   "BUL:Les mesures restent celles du son complet pendant l'écoute.",
   "BUL:L'écoute filtre vraiment la piste : <b>évitez-la pendant un concert ou un enregistrement</b>.",
  ]),
  ('6. VU-mètre et crêtes', [
   "Le VU-mètre suit VIEW : un seul en L + R (moyenne des deux canaux), deux en L / R ou M / S. <b>0 VU</b> correspond par défaut à "
   "<b>−18 dBFS RMS</b>, comme sur les autres RM : un sinus de −18 dBFS RMS (−15 dBFS en crête) affiche 0. Cette valeur se règle de −40 à 0.",
   "Les crêtes restent toujours en gauche / droite, pour voir si un canal sature. MAX garde la plus haute ; un clic dessus l'efface.",
  ]),
  ('7. Plusieurs sondes', [
   "BUL:Chaque sonde prend toute seule un <b>numéro</b> libre (32 au maximum).",
   "BUL:<b>NAME</b> : le nom de la piste par défaut (REAPER 7.81 ou plus récent), mis à jour si vous la renommez. Tapez un autre nom si vous "
   "voulez ; effacez-le pour revenir à celui de la piste.",
   "BUL:<b>COMPARE WITH</b> superpose la courbe d'une autre sonde, dans la même vue.",
   "BUL:<b>Avant / après un effet</b> : une sonde de chaque côté, puis COMPARE WITH sur la seconde.",
  ]),
  ('8. Dans la piste et la table de mixage', [
   "Clic droit sur l'effet &gt; <b>Show in track controls</b> ou <b>Show in mixer</b> : le spectre et les crêtes s'affichent en petit.",
  ]),
  ('9. Souris et clavier', None),
  ('10. Questions fréquentes', [
   "QA:La courbe de l'autre sonde n'apparaît pas.|« NOT RUNNING » indique qu'elle est désactivée ou supprimée. Choisissez-en une autre dans COMPARE WITH.",
   "QA:Le champ NAME affiche « click to name ».|Votre version de REAPER est antérieure à la 7.81 : tapez le nom à la main.",
   "QA:Mon générateur à −18 dB affiche −3 VU.|Il indique sans doute une crête. Réglez 0 VU sur −21 pour qu'il affiche 0.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('PROBE', '1 à 32 (automatique)', 'Numéro de la sonde.'),
  ('NAME', 'texte (déf. nom de la piste)', 'Nom de la sonde (§ 7).'),
  ('COMPARE WITH', 'OFF / une autre sonde', 'Superpose la courbe d\'une autre sonde.'),
  ('VIEW', 'L+R, L/R, M/S (déf. L+R)', 'Courbes et VU-mètre combinés, gauche / droite ou mid / side.'),
  ('DETAIL', '1/3, 1/6, 1/12, 1/24 (déf. 1/12)', 'Finesse du spectre, en fraction d\'octave.'),
  ('SMOOTH', 'OFF / LOW / MED / HIGH (déf. OFF)', 'Adoucit les courbes.'),
  ('SPEED', 'FAST / MED / SLOW (déf. MED)', 'Rapidité du spectre.'),
  ('TOP', 'jusqu\'à +20 dBFS (déf. 0)', 'Valeur du haut de l\'échelle.'),
  ('RANGE', '60 / 80 / 100 dB (déf. 80)', 'Hauteur affichée.'),
  ('MAX', 'on / off (déf. off)', 'Garde la courbe la plus haute atteinte.'),
  ('0 VU', '−40 à 0 dBFS (déf. −18)', 'Calibration du VU-mètre.'),
  ('RESET', 'bouton', 'Efface les crêtes et la courbe MAX.'),
 ],
)
PR['EN'] = dict(
 sub="Measuring probe: spectrum, peaks and VU meter",
 cap="The RMprobe panel (rendered from the plug-in code, green colour): M / S view, compared with another probe placed before an equaliser.",
 S=[
  ('1. Overview', [
   "<b>RMprobe</b> goes anywhere in an FX chain and shows the sound at that point: spectrum analyser, peaks and VU meter. Several probes can be "
   "compared, for example before and after an equaliser. <b>Zero latency</b>; the sound is only changed while you listen to a zone (§ 5).",
   "IMAGE",
  ]),
  ('2. Installation', inst('EN', 'RMprobe', 'Utility', PRE_EN)),
  ('3. Controls', ['TABLE']),
  ('4. The spectrum', [
   "BUL:<b>3 dB per octave slope</b>: pink noise is displayed flat. A balanced mix therefore gives a fairly even curve, easy to read.",
   "BUL:<b>VIEW</b>: <b>L + R</b> = one combined curve; <b>L / R</b> = left and right; <b>M / S</b> = mid and side, in two colours. "
   "A perfectly mono sound shows nothing on the side.",
   "BUL:<b>SMOOTH</b> rounds the curves. A single frequency then spreads and looks lower: choose OFF to read an exact level.",
   "BUL:<b>TOP and RANGE</b> frame the scale: TOP is the value at the top (up to +20 dBFS), RANGE the height displayed. "
   "The bottom can go down to −140 dBFS. The wheel over the spectrum scrolls the scale.",
   "BUL:<b>Pointer</b>: frequency, note and level under the mouse.",
  ]),
  ('5. Listening to a zone of the spectrum', [
   "Hold <b>Ctrl + click</b> (Cmd + click on Mac) on the spectrum: you only hear the zone under the pointer. Drag to move it, release to get the normal "
   "sound back. <b>Ctrl + wheel</b> narrows (up) or widens (down) the zone, from 1/6 octave to 4 octaves.",
   "BUL:The measurements stay those of the full sound while you listen.",
   "BUL:Listening really filters the track: <b>avoid it during a show or a recording</b>.",
  ]),
  ('6. VU meter and peaks', [
   "The VU meter follows VIEW: a single one for L + R (average of both channels), two for L / R or M / S. <b>0 VU</b> is "
   "<b>−18 dBFS RMS</b> by default, like the other RM plug-ins: a sine at −18 dBFS RMS (−15 dBFS peak) reads 0. This value can be set from −40 to 0.",
   "Peaks always stay left / right, to show whether a channel clips. MAX keeps the highest one; click it to clear it.",
  ]),
  ('7. Several probes', [
   "BUL:Each probe takes a free <b>number</b> by itself (32 at most).",
   "BUL:<b>NAME</b>: the track name by default (REAPER 7.81 or later), updated when you rename the track. Type another name if you like; "
   "erase it to go back to the track name.",
   "BUL:<b>COMPARE WITH</b> overlays the curve of another probe, in the same view.",
   "BUL:<b>Before / after an effect</b>: one probe on each side, then COMPARE WITH on the second one.",
  ]),
  ('8. In the track and mixer panels', [
   "Right-click the effect &gt; <b>Show in track controls</b> or <b>Show in mixer</b>: the spectrum and peaks are shown in small size.",
  ]),
  ('9. Mouse and keyboard', None),
  ('10. Frequently asked questions', [
   "QA:The curve of the other probe does not appear.|“NOT RUNNING” means it is bypassed or removed. Choose another one in COMPARE WITH.",
   "QA:The NAME field shows “click to name”.|Your REAPER version is older than 7.81: type the name yourself.",
   "QA:My generator at −18 dB reads −3 VU.|It probably shows a peak level. Set 0 VU to −21 to make it read 0.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('PROBE', '1 to 32 (automatic)', 'Number of the probe.'),
  ('NAME', 'text (def. track name)', 'Name of the probe (§ 7).'),
  ('COMPARE WITH', 'OFF / another probe', 'Overlays the curve of another probe.'),
  ('VIEW', 'L+R, L/R, M/S (def. L+R)', 'Combined, left / right or mid / side curves and VU meter.'),
  ('DETAIL', '1/3, 1/6, 1/12, 1/24 (def. 1/12)', 'Resolution of the spectrum, in fractions of an octave.'),
  ('SMOOTH', 'OFF / LOW / MED / HIGH (def. OFF)', 'Softens the curves.'),
  ('SPEED', 'FAST / MED / SLOW (def. MED)', 'Speed of the spectrum.'),
  ('TOP', 'up to +20 dBFS (def. 0)', 'Value at the top of the scale.'),
  ('RANGE', '60 / 80 / 100 dB (def. 80)', 'Height displayed.'),
  ('MAX', 'on / off (def. off)', 'Keeps the highest curve reached.'),
  ('0 VU', '−40 to 0 dBFS (def. −18)', 'VU meter calibration.'),
  ('RESET', 'button', 'Clears the peaks and the MAX curve.'),
 ],
)
KB.update({
 'RMdelta': ("Valeurs saisissables : MAKE-UP, LATENCY en ms (PAIR ouvre un menu).", "Typable values: MAKE-UP, LATENCY in ms (PAIR opens a menu)."),
 'RMprobe': ("Valeurs saisissables : TOP, 0 VU. Un clic suffit pour PROBE et NAME.", "Typable values: TOP, 0 VU. A single click is enough for PROBE and NAME."),
})
TM.update({'RMdelta': ('', ''), 'RMprobe': ('', '')})

if __name__ == '__main__':
    for P in (DL, PR):
        for lang in ('FR', 'EN'): print(build(P, lang))
