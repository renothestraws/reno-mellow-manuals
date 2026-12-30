# Manuel RMautovoxComp (FR / EN)
# python3 make_manual_dyn7.py (dans plugins/) ; mise en page et textes communs de make_manual_dyn.py
from make_manual_dyn import install_fr, install_en, KB, TM, build

AV = dict(name='RMautovoxComp', img='rmautovoxcomp_face.png', version='1.2')
AV['FR'] = dict(
 sub="Compresseur de voix automatique : une écoute, six étages réglés tout seuls",
 cap="La façade de RMautovoxComp (rendu par le code du plug-in, couleur verte, après un Learn, sur une phrase forte).",
 S=[
  ('1. Présentation', [
   "<b>RMautovoxComp</b> compresse une voix sans qu'on ait à régler un seuil. On clique sur <b>LEARN</b>, on fait chanter ou parler, on "
   "clique sur <b>STOP</b> : le plug-in règle lui-même six étages qui se partagent le travail. Chacun agit peu, et l'ensemble tient la "
   "voix sans l'écraser.",
   "IMAGE",
   "La façade est un rack 19 pouces, pensé pour le docker du bas de REAPER ; elle s'ouvre aussi en fenêtre flottante. "
   "<b>Latence nulle</b> : utilisable au mixage comme sur scène.",
  ]),
  ('2. Installation', install_fr('RMautovoxComp')),
  ('3. Le Learn, pas à pas', [
   "<b>1.</b> Insérez RMautovoxComp sur la piste de voix. Tant qu'aucun Learn n'est fait, il ne compresse pas et LEARN clignote. "
   "<b>2.</b> Cliquez sur <b>LEARN</b>, puis lancez la lecture ou faites chanter. Au premier Learn, la voix passe sans traitement ; le temps s'affiche. "
   "<b>3.</b> Cliquez sur <b>STOP</b> après <b>15 secondes au moins</b>. Le calcul prend en général moins d'une seconde.",
   "BUL:Donnez-lui <b>le passage le plus fort</b> de la chanson, avec un ou deux silences : il y mesure le bruit de fond.",
   "BUL:<b>Évitez les plosives et les chocs de micro</b> pendant le Learn : la crête la plus forte sert de référence de niveau (§ 6).",
   "BUL:Un Learn de moins de 15 secondes, ou presque sans voix, est refusé (<b>TOO SHORT</b>, <b>NOT ENOUGH VOICE</b>) et l'ancien réglage est conservé.",
   "BUL:On peut lui faire écouter un morceau entier ; seules les 10 premières minutes comptent. Le résultat est enregistré avec le projet.",
   "BUL:<b>Refaire un Learn ne coupe pas le traitement</b> : les réglages en place continuent de travailler pendant l'analyse, puis glissent "
   "vers les nouveaux en une demi-seconde. On peut donc réapprendre une voix en plein concert.",
  ]),
  ('4. Réglages', ['TABLE']),
  ('5. Les six étages', [
   "Les barres montrent en direct ce que fait chaque étage ; le trait blanc marque la valeur visée. Les réglages trouvés par le Learn "
   "suffisent, mais chaque étage peut être ajusté :",
   "BUL:<b>Double-clic sur le nom</b> : coupe l'étage ou le remet en service. Coupé, il est grisé et affiche <b>OFF</b>.",
   "BUL:<b>Trait blanc</b> : c'est un fader. Tirez-le de 0 (rien) jusqu'au double de la valeur d'origine ; la valeur visée s'affiche à droite.",
   "BUL:Les étages suivants gardent leur propre cible et la crête de sortie ne bouge pas : inutile de refaire un Learn.",
   "BUL:Ces commandes demandent un Learn fait avec la version 1.1 ou plus récente (sinon : <b>LEARN FIRST</b>). Un projet réglé en 1.0 garde son son.",
   "TABLE4",
   "Les étages 2 et 3 visent leur cible sur les passages forts du Learn. Si le chanteur crie plus fort que pendant l'analyse, ils "
   "compriment davantage. La détection est commune aux deux canaux et ignore le grave sous 100 Hz : une plosive ne fait pas plonger la voix.",
  ]),
  ('6. Les niveaux', [
   "<b>Sortie</b> : la compression libère de la marge, et RMautovoxComp la récupère. La crête la plus forte du Learn ressort "
   "<b>au même niveau crête qu'à l'entrée</b> ; la voix paraît donc plus forte. Le premier Learn met OUTPUT VOLUME à 0 dB, les suivants gardent votre correction. 0 dB veut dire "
   "« même crête qu'à l'entrée ».",
   "<b>INPUT GAIN</b> est placé par le Learn pour amener la voix à −18 dBFS RMS. Ensuite, il devient un potard « plus ou moins de "
   "compression » : +3 dB poussent la voix dans les étages, et le volume perçu reste à peu près stable. En le baissant, les crêtes de "
   "sortie peuvent monter de quelques dB.",
   "Un écrêteur de sécurité à 0 dBFS, invisible et toujours actif, termine la chaîne.",
  ]),
  ('7. Le mode LIVE', [
   "<b>LIVE</b> divise par deux ce que font les étages 2 à 5 (en dB), sans refaire de Learn. Le clipper reste entier pour protéger la "
   "sono, et l'expandeur garde ses 9 dB avec un seuil <b>4,5 dB plus haut</b> : il retient mieux la repisse entre les phrases. "
   "Le niveau de sortie est recalé pour ce mode.",
   "BUL:Avant d'allumer le plug-in sur scène, <b>baissez OUTPUT VOLUME ou le fader</b>, puis remontez : la voix sort plus forte qu'avant, "
   "et le risque de larsen augmente d'autant.",
  ]),
  ('8. Souris et clavier', None),
  ('9. Questions fréquentes', [
   "QA:La voix est beaucoup trop forte après le Learn.|Une plosive ou un choc a servi de référence. Refaites un Learn sur un passage "
   "propre, ou baissez OUTPUT VOLUME.",
   "QA:Je veux moins de compression.|Baissez INPUT GAIN de quelques dB, allumez LIVE, ou tirez vers la gauche le trait blanc d'un étage. Ctrl-clic sur INPUT GAIN revient à la valeur du Learn.",
   "QA:Les fins de phrases murmurées sont mangées.|C'est l'expandeur. Baissez ou coupez l'étage EXP, éteignez LIVE si possible, ou refaites un Learn sur un passage moins fort.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('LEARN / STOP', 'bouton', 'Lance et arrête l\'analyse de la voix (§ 3).'),
  ('INPUT GAIN', '−36 à +36 dB', 'Placé par le Learn ; ensuite, plus ou moins de compression (§ 6).'),
  ('OUTPUT VOLUME', '−24 à +24 dB (déf. 0)', 'Volume de sortie ; 0 = même crête qu\'à l\'entrée.'),
  ('LIVE', 'on / off (déf. off)', 'Compression divisée par deux, expandeur plus actif (§ 7).'),
  ('Nom d\'un étage', 'double-clic', 'Coupe ou remet l\'étage (§ 5).'),
  ('Trait blanc', '0 à 2× la valeur d\'origine', 'Dose l\'étage : EXP 0–18, FET 0–9, OPTO et UPWARD 0–6, RMS 0–3, CLIP 0–6 dB (§ 5).'),
 ],
 hd4=('Étage', 'Ce qu\'il fait', 'Détail'),
 rows4=[
  ('1  EXP', 'jusqu\'à −9 dB', 'Expandeur 2:1 repris du RM9000JDYN (seuil −9 dB, hold 150 ms, release 0,30 s, attaque rapide) : baisse le bruit entre les phrases.'),
  ('2  FET', 'vise −4,5 dB', 'Type RM1176, attack 3, release 7, ratio 4:1 : tient les attaques.'),
  ('3  OPTO', 'vise −3 dB', 'Type RM2A : nivelle la voix en douceur.'),
  ('4  UPWARD', '+3 dB au plus', 'Remonte les mots faibles, jamais le bruit de fond mesuré.'),
  ('5  RMS', '−1,5 dB au plus', 'Compression lente à release automatique, pour lier.'),
  ('6  CLIP', 'pics seulement', 'Soft clipper calé sur les crêtes courantes de la voix.'),
 ],
)
AV['EN'] = dict(
 sub="Automatic vocal compressor: listen once, six stages set themselves",
 cap="The RMautovoxComp panel (rendered from the plug-in code, green colour, after a Learn, on a loud phrase).",
 S=[
  ('1. Overview', [
   "<b>RMautovoxComp</b> compresses a voice without a single threshold to set. Click <b>LEARN</b>, have the singer sing or speak, click "
   "<b>STOP</b>: the plug-in sets six stages that share the work. Each one does a little, and together they hold the voice without "
   "crushing it.",
   "IMAGE",
   "The panel is a 19-inch rack made for REAPER's bottom docker; it also opens in a floating window. <b>Zero latency</b>: it works for "
   "mixing and on stage.",
  ]),
  ('2. Installation', install_en('RMautovoxComp')),
  ('3. Learn, step by step', [
   "<b>1.</b> Insert RMautovoxComp on the vocal track. Until a Learn is done it does not compress, and LEARN blinks. "
   "<b>2.</b> Click <b>LEARN</b>, then start playback or have the singer sing. On the first Learn the voice passes unprocessed; the time is shown. "
   "<b>3.</b> Click <b>STOP</b> after <b>at least 15 seconds</b>. The calculation usually takes less than a second.",
   "BUL:Give it <b>the loudest part</b> of the song, with one or two silences: that is where it measures the background noise.",
   "BUL:<b>Avoid plosives and mic bumps</b> during Learn: the loudest peak is the level reference (§ 6).",
   "BUL:A Learn under 15 seconds, or with hardly any voice, is refused (<b>TOO SHORT</b>, <b>NOT ENOUGH VOICE</b>) and the previous settings are kept.",
   "BUL:It can listen to a whole song; only the first 10 minutes count. The result is saved with the project.",
   "BUL:<b>Learning again does not interrupt the processing</b>: the current settings keep working during the analysis, then glide to the new "
   "ones in half a second. You can re-learn a voice in the middle of a show.",
  ]),
  ('4. Controls', ['TABLE']),
  ('5. The six stages', [
   "The bars show live what each stage does; the white line marks the amount it aims at. The settings found by Learn are enough, but "
   "each stage can be adjusted:",
   "BUL:<b>Double-click the name</b>: switches the stage off or back on. When off, it is greyed out and shows <b>OFF</b>.",
   "BUL:<b>White line</b>: it is a fader. Drag it from 0 (nothing) up to twice the original amount; the target value is shown on the right.",
   "BUL:The next stages keep their own target and the output peak stays put: no need to run Learn again.",
   "BUL:These controls need a Learn made with version 1.1 or later (otherwise: <b>LEARN FIRST</b>). A project set with 1.0 keeps its sound.",
   "TABLE4",
   "Stages 2 and 3 aim at their target on the loud parts of the Learn. If the singer gets louder than during the analysis, they compress "
   "more. Detection is common to both channels and ignores the low end below 100 Hz: a plosive does not make the voice duck.",
  ]),
  ('6. Levels', [
   "<b>Output</b>: compression frees up headroom, and RMautovoxComp takes it back. The loudest peak of the Learn comes out "
   "<b>at the same peak level as it went in</b>, so the voice sounds louder. The first Learn puts OUTPUT VOLUME at 0 dB, the next ones keep your correction. 0 dB means "
   "« same peak as the input ».",
   "<b>INPUT GAIN</b> is set by Learn to bring the voice to −18 dBFS RMS. After that it becomes a « more or less compression » knob: "
   "+3 dB drives the voice into the stages while the perceived volume stays about the same. When you turn it down, output peaks can rise by "
   "a few dB.",
   "An invisible, always-on safety clipper at 0 dBFS ends the chain.",
  ]),
  ('7. LIVE mode', [
   "<b>LIVE</b> halves what stages 2 to 5 do (in dB), with no new Learn. The clipper stays full to protect the PA, and the expander "
   "keeps its 9 dB with a threshold <b>4.5 dB higher</b>: it holds back more bleed between phrases. The output level is matched for this mode.",
   "BUL:Before turning the plug-in on on stage, <b>lower OUTPUT VOLUME or the fader</b>, then bring it up: the voice comes out louder than "
   "before, and the feedback risk grows accordingly.",
  ]),
  ('8. Mouse and keyboard', None),
  ('9. FAQ', [
   "QA:The voice is far too loud after Learn.|A plosive or a bump was used as the reference. Run Learn again on a clean part, or lower "
   "OUTPUT VOLUME.",
   "QA:I want less compression.|Turn INPUT GAIN down a few dB, turn LIVE on, or drag a stage's white line to the left. Ctrl-click INPUT GAIN to go back to the learned value.",
   "QA:Whispered phrase endings get swallowed.|That is the expander. Lower or switch off the EXP stage, turn LIVE off if you can, or run Learn on a quieter part.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('LEARN / STOP', 'button', 'Starts and stops the voice analysis (§ 3).'),
  ('INPUT GAIN', '−36 to +36 dB', 'Set by Learn; then, more or less compression (§ 6).'),
  ('OUTPUT VOLUME', '−24 to +24 dB (def. 0)', 'Output volume; 0 = same peak as the input.'),
  ('LIVE', 'on / off (def. off)', 'Half the compression, more active expander (§ 7).'),
  ('Stage name', 'double-click', 'Switches the stage off or on (§ 5).'),
  ('White line', '0 to 2× the original amount', 'Sets the stage amount: EXP 0–18, FET 0–9, OPTO and UPWARD 0–6, RMS 0–3, CLIP 0–6 dB (§ 5).'),
 ],
 hd4=('Stage', 'What it does', 'Detail'),
 rows4=[
  ('1  EXP', 'down to −9 dB', '2:1 expander from RM9000JDYN (threshold −9 dB, hold 150 ms, release 0.30 s, fast attack): lowers noise between phrases.'),
  ('2  FET', 'aims at −4.5 dB', 'RM1176 type, attack 3, release 7, ratio 4:1: holds the attacks.'),
  ('3  OPTO', 'aims at −3 dB', 'RM2A type: levels the voice gently.'),
  ('4  UPWARD', '+3 dB at most', 'Lifts quiet words, never the measured background noise.'),
  ('5  RMS', '−1.5 dB at most', 'Slow compression with automatic release, as glue.'),
  ('6  CLIP', 'peaks only', 'Soft clipper set on the usual peaks of the voice.'),
 ],
)
KB.update({'RMautovoxComp': ("Un clic sur la valeur affichée ouvre aussi la saisie. Ctrl-clic sur INPUT GAIN revient à la valeur trouvée par le Learn. Les traits blancs suivent les mêmes règles : Shift, Ctrl-clic, molette, saisie.",
                             "Clicking the displayed value also opens the entry box. Ctrl-click INPUT GAIN to go back to the value found by Learn. The white lines follow the same rules: Shift, Ctrl-click, wheel, typing.")})
TM.update({'RMautovoxComp': ('', '')})

if __name__ == '__main__':
    for lang in ('FR', 'EN'): print(build(AV, lang))
