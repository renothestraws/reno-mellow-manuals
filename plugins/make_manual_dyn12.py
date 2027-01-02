# Manuel RMautobusComp (FR / EN)
# python3 make_manual_dyn12.py (dans plugins/) ; mise en page et textes communs de make_manual_dyn.py
from make_manual_dyn import install_fr, install_en, KB, TM, build

BC = dict(name='RMautobusComp', img='rmautobuscomp_drums.png', version='1.1')
BC['FR'] = dict(
 sub="Compresseur de bus automatique : une écoute, trois modules réglés tout seuls",
 cap="La façade de RMautobusComp en mode DRUMS (rendu par le code du plug-in, couleur verte, après un Learn sur un bus de batterie).",
 S=[
  ('1. Présentation', [
   "<b>RMautobusComp</b> compresse un groupe entier : un bus de batterie, un bus d'instruments, un bus de voix ou le master. "
   "On clique sur <b>LEARN</b>, on joue, on clique sur <b>STOP</b> : il mesure le bus et règle trois modules à la suite, toujours les mêmes, "
   "repris de trois plug-ins RM : <b>RMEL8</b>, <b>RMGbuss</b> et <b>RM1982clip</b>.",
   "IMAGE",
   "Pour une piste seule, les autres plug-ins de la série (RMautovoxComp, RMautodrumDyn, RMautobassDyn, RMautoguitarDyn, RMautoallDyn) sont plus adaptés. "
   "La façade est un rack 19 pouces, pensé pour le docker du bas de REAPER. <b>Latence nulle</b> : utilisable au mixage comme sur scène.",
  ]),
  ('2. Installation', install_fr('RMautobusComp')),
  ('3. Le Learn, pas à pas', [
   "<b>1.</b> Choisissez le mode : <b>DRUMS</b>, <b>INSTRUMENT</b>, <b>VOICE</b> ou <b>MASTER</b>. Tant qu'aucun Learn n'est fait, rien n'est traité et LEARN clignote. "
   "<b>2.</b> Cliquez sur <b>LEARN</b>, puis lancez la lecture sur <b>le passage le plus fort du morceau</b>. "
   "<b>3.</b> Cliquez sur <b>STOP</b> après <b>15 secondes au moins</b>, et gardez la fenêtre du plug-in ouverte pendant le calcul.",
   "BUL:Il faut au moins 3 secondes de son, sinon le Learn est refusé (<b>NOT ENOUGH SIGNAL</b>), comme un Learn trop court (<b>TOO SHORT</b>), "
   "et l'ancien réglage est conservé.",
   "BUL:Durée utile : environ 2 min 10 à 48 kHz. Au-delà, la suite n'est pas analysée.",
   "BUL:<b>Refaire un Learn ne coupe pas le traitement</b> : les réglages en place continuent de travailler pendant l'analyse, puis glissent "
   "vers les nouveaux en une demi-seconde.",
   "BUL:<b>Chaque mode garde son propre Learn</b> et ses propres réglages. Tout est enregistré avec le projet.",
  ]),
  ('4. Réglages', ['TAB:ctl',
   "<b>Le trait blanc est un fader</b> : tirez-le de 0 (rien) jusqu'au double de la valeur d'origine. Les autres modules gardent leur propre cible, "
   "inutile de refaire un Learn. Ces commandes demandent un Learn (sinon : <b>LEARN FIRST</b>).",
  ]),
  ('5. Les trois modules', [
   "<b>1  NUKE</b> (RMEL8) : une compression très forte, réglée en NUKE, mélangée à 35 % avec le son d'origine. Les sons faibles remontent, les attaques restent. "
   "Le chiffre affiché est la réduction du compresseur lui-même, <b>avant</b> ce mélange : le son final bouge beaucoup moins. En mode MASTER, ce module s'appelle <b>COLOR</b> : il ne compresse pas, il ajoute seulement une couleur.",
   "<b>2  GLUE</b> (RMGbuss en 2:1) : une compression douce qui soude les éléments du bus entre eux.",
   "<b>3  CLIP</b> (RM1982clip) : rabote les crêtes les plus fortes. Il ne dépasse jamais sa valeur.",
   "<b>Mode DRUMS</b>", 'TAB:m1', "<b>Mode INSTRUMENT</b>", 'TAB:m2', "<b>Mode VOICE</b>", 'TAB:m3', "<b>Mode MASTER</b>", 'TAB:m4',
   "IMG:rmautobuscomp_master.png|Le mode MASTER : le premier module affiche un taux de distorsion, en %.",
  ]),
  ('6. Les niveaux et le mode LIVE', [
   "<b>Sortie</b> : la crête la plus forte du passage appris ressort <b>au niveau où elle est entrée</b>, même quand on règle ou coupe un module. "
   "La place gagnée par la compression devient donc du volume : le bus sonne plus fort, sans que ses crêtes montent. "
   "Un écrêteur de sécurité à 0 dBFS, invisible et toujours actif, termine la chaîne.",
   "<b>INPUT GAIN</b> est placé par le Learn. Ensuite, il devient un potard « plus ou moins de compression », à crête constante. "
   "Ctrl-clic revient à la valeur du Learn.",
   "<b>LIVE</b> divise par deux (en dB) la réduction de NUKE et de GLUE, sans refaire de Learn. CLIP et COLOR restent entiers.",
   "NUKE traite la gauche et la droite séparément ; GLUE applique la même réduction aux deux canaux.",
  ]),
  ('7. Souris et clavier', None),
  ('8. Questions fréquentes', [
   "QA:Le bus est plus fort quand le plug-in est actif.|C'est voulu : les crêtes sont au même niveau, mais le son est plus dense. Pour comparer à volume égal, baissez OUTPUT VOLUME.",
   "QA:Je veux moins de compression.|Allumez LIVE, baissez INPUT GAIN de quelques dB, ou tirez vers la gauche le trait blanc d'un module.",
   "QA:Le chiffre de NUKE ou de GLUE dépasse sa valeur par moments.|C'est normal : la cible est celle du jeu courant, les coups les plus forts vont au-delà. Seul CLIP a un maximum strict.",
   "QA:12 dB de réduction sur une batterie, ce n'est pas trop ?|Non : ce son très compressé ne compte que pour 35 % du mélange. Les 65 % restants sont le son d'origine.",
   "QA:Le refrain compresse beaucoup plus que le couplet.|Le Learn a sans doute été fait sur un passage calme. Refaites-le sur le passage le plus fort.",
   "QA:Je l'utilise sur mes bus et aussi sur le master ?|Oui, c'est prévu : mettez une instance par bus dans son mode, puis une en mode MASTER. Faites les Learn des bus d'abord, le master en dernier.",
  ]),
 ],
 hd=('Nom', 'Valeur', 'Détail'),
 ctl=[
  ('LEARN / STOP', 'bouton', 'Lance et arrête l\'analyse (§ 3).'),
  ('DRUMS … MASTER', '4 boutons', 'Choisit le mode (§ 5).'),
  ('INPUT GAIN', '−36 à +36 dB', 'Placé par le Learn ; ensuite, plus ou moins de compression (§ 6).'),
  ('OUTPUT VOLUME', '−24 à +24 dB (déf. 0)', 'Volume de sortie (§ 6).'),
  ('LIVE', 'on / off (déf. off)', 'Compression divisée par deux (§ 6).'),
  ('Nom d\'un module', 'double-clic', 'Coupe ou remet le module (grisé, OFF).'),
  ('Trait blanc', '0 à 2× l\'origine', 'Dose le module.'),
 ],
 m1=[
  ('1  NUKE', '12 dB (0 à 24)', 'Attack 7,3, release 3,0, distorsion DIST 3, mix 35 %.'),
  ('2  GLUE', '2 dB (0 à 4)', 'Attack 30 ms, release 0,1 s, détection au-dessus de 84 Hz.'),
  ('3  CLIP', '3 dB max (0 à 6)', 'Écrêtage dur (knee 0 %).'),
 ],
 m2=[
  ('1  NUKE', '9 dB (0 à 18)', 'Attack 1,3, release 2,1, sans distorsion ajoutée, mix 35 %.'),
  ('2  GLUE', '2 dB (0 à 4)', 'Attack 0,1 ms, release Auto, détection au-dessus de 149 Hz.'),
  ('3  CLIP', '2 dB max (0 à 4)', 'Écrêtage très doux (knee 100 %).'),
 ],
 m3=[
  ('1  NUKE', '9 dB (0 à 18)', 'Attack 2,1, release 2,1, distorsion DIST 2, mix 35 %.'),
  ('2  GLUE', '2 dB (0 à 4)', 'Attack 3 ms, release Auto, détection au-dessus de 149 Hz.'),
  ('3  CLIP', '3 dB max (0 à 6)', 'Écrêtage intermédiaire (knee 49 %).'),
 ],
 m4=[
  ('1  COLOR', '1 % max (0 à 2)', 'Distorsion DIST 2, sans compression. Le taux est atteint sur la crête la plus forte et ne monte pas au-delà.'),
  ('2  GLUE', '1 dB (0 à 2)', 'Attack 10 ms, release Auto, détection au-dessus de 107 Hz.'),
  ('3  CLIP', '1 dB max (0 à 2)', 'Écrêtage dur (knee 0 %).'),
 ],
)
BC['EN'] = dict(
 sub="Automatic bus compressor: listen once, three modules set themselves",
 cap="The RMautobusComp panel in DRUMS mode (rendered from the plug-in code, green colour, after a Learn on a drum bus).",
 S=[
  ('1. Overview', [
   "<b>RMautobusComp</b> compresses a whole group: a drum bus, an instrument bus, a vocal bus or the master. "
   "Click <b>LEARN</b>, play, click <b>STOP</b>: it measures the bus and sets three modules in a row, always the same ones, "
   "taken from three RM plug-ins: <b>RMEL8</b>, <b>RMGbuss</b> and <b>RM1982clip</b>.",
   "IMAGE",
   "For a single track, the other plug-ins of the series (RMautovoxComp, RMautodrumDyn, RMautobassDyn, RMautoguitarDyn, RMautoallDyn) are a better fit. "
   "The panel is a 19-inch rack made for REAPER's bottom docker. <b>Zero latency</b>: it works for mixing and on stage.",
  ]),
  ('2. Installation', install_en('RMautobusComp')),
  ('3. Learn, step by step', [
   "<b>1.</b> Pick the mode: <b>DRUMS</b>, <b>INSTRUMENT</b>, <b>VOICE</b> or <b>MASTER</b>. Until a Learn is done nothing is processed, and LEARN blinks. "
   "<b>2.</b> Click <b>LEARN</b>, then start playback on <b>the loudest part of the song</b>. "
   "<b>3.</b> Click <b>STOP</b> after <b>at least 15 seconds</b>, and keep the plug-in window open during the calculation.",
   "BUL:It needs at least 3 seconds of sound, otherwise Learn is refused (<b>NOT ENOUGH SIGNAL</b>), as is a Learn that is too short (<b>TOO SHORT</b>), "
   "and the previous settings are kept.",
   "BUL:Useful length: about 2 min 10 at 48 kHz. Anything after that is not analyzed.",
   "BUL:<b>Learning again does not interrupt the processing</b>: the current settings keep working during the analysis, then glide to the new "
   "ones in half a second.",
   "BUL:<b>Each mode keeps its own Learn</b> and its own settings. Everything is saved with the project.",
  ]),
  ('4. Controls', ['TAB:ctl',
   "<b>The white line is a fader</b>: drag it from 0 (nothing) up to twice the original amount. The other modules keep their own target, "
   "no need to run Learn again. These controls need a Learn (otherwise: <b>LEARN FIRST</b>).",
  ]),
  ('5. The three modules', [
   "<b>1  NUKE</b> (RMEL8): very heavy compression, set to NUKE and blended at 35% with the original sound. Quiet sounds come up, attacks stay. "
   "The figure shown is the reduction of the compressor itself, <b>before</b> that blend: the final sound moves much less. In MASTER mode this module is called <b>COLOR</b>: it does not compress, it only adds colour.",
   "<b>2  GLUE</b> (RMGbuss at 2:1): gentle compression that holds the parts of the bus together.",
   "<b>3  CLIP</b> (RM1982clip): shaves the loudest peaks. It never goes past its value.",
   "<b>DRUMS mode</b>", 'TAB:m1', "<b>INSTRUMENT mode</b>", 'TAB:m2', "<b>VOICE mode</b>", 'TAB:m3', "<b>MASTER mode</b>", 'TAB:m4',
   "IMG:rmautobuscomp_master.png|MASTER mode: the first module shows an amount of distortion, in %.",
  ]),
  ('6. Levels and LIVE mode', [
   "<b>Output</b>: the loudest peak of the learned part comes out <b>at the level it came in</b>, even when you adjust or switch off a module. "
   "The headroom gained by the compression becomes volume: the bus sounds louder, without higher peaks. "
   "An invisible, always-on safety clipper at 0 dBFS ends the chain.",
   "<b>INPUT GAIN</b> is set by Learn. After that it becomes a « more or less compression » knob, at constant peak level. "
   "Ctrl-click goes back to the learned value.",
   "<b>LIVE</b> halves (in dB) the reduction of NUKE and GLUE, with no new Learn. CLIP and COLOR stay full.",
   "NUKE processes left and right separately; GLUE applies the same reduction to both channels.",
  ]),
  ('7. Mouse and keyboard', None),
  ('8. FAQ', [
   "QA:The bus is louder when the plug-in is on.|That is intended: the peaks are at the same level, but the sound is denser. To compare at equal volume, turn OUTPUT VOLUME down.",
   "QA:I want less compression.|Turn LIVE on, turn INPUT GAIN down a few dB, or drag a module's white line to the left.",
   "QA:The NUKE or GLUE figure sometimes goes past its value.|That is normal: the target is for typical playing, the loudest hits go further. Only CLIP has a strict maximum.",
   "QA:Isn't 12 dB of reduction too much for drums?|No: that heavily compressed sound is only 35% of the blend. The other 65% is the original sound.",
   "QA:The chorus is compressed far more than the verse.|Learn was probably run on a quiet part. Run it again on the loudest part.",
   "QA:Can I use it on my buses and on the master too?|Yes, that is the idea: one instance per bus in its own mode, then one in MASTER mode. Run Learn on the buses first, on the master last.",
  ]),
 ],
 hd=('Name', 'Value', 'Detail'),
 ctl=[
  ('LEARN / STOP', 'button', 'Starts and stops the analysis (§ 3).'),
  ('DRUMS … MASTER', '4 buttons', 'Selects the mode (§ 5).'),
  ('INPUT GAIN', '−36 to +36 dB', 'Set by Learn; then, more or less compression (§ 6).'),
  ('OUTPUT VOLUME', '−24 to +24 dB (def. 0)', 'Output volume (§ 6).'),
  ('LIVE', 'on / off (def. off)', 'Half the compression (§ 6).'),
  ('Module name', 'double-click', 'Switches the module off or on (greyed out, OFF).'),
  ('White line', '0 to 2× the original', 'Sets the module amount.'),
 ],
 m1=[
  ('1  NUKE', '12 dB (0 to 24)', 'Attack 7.3, release 3.0, DIST 3 distortion, 35% mix.'),
  ('2  GLUE', '2 dB (0 to 4)', 'Attack 30 ms, release 0.1 s, detection above 84 Hz.'),
  ('3  CLIP', '3 dB max (0 to 6)', 'Hard clipping (0% knee).'),
 ],
 m2=[
  ('1  NUKE', '9 dB (0 to 18)', 'Attack 1.3, release 2.1, no added distortion, 35% mix.'),
  ('2  GLUE', '2 dB (0 to 4)', 'Attack 0.1 ms, Auto release, detection above 149 Hz.'),
  ('3  CLIP', '2 dB max (0 to 4)', 'Very soft clipping (100% knee).'),
 ],
 m3=[
  ('1  NUKE', '9 dB (0 to 18)', 'Attack 2.1, release 2.1, DIST 2 distortion, 35% mix.'),
  ('2  GLUE', '2 dB (0 to 4)', 'Attack 3 ms, Auto release, detection above 149 Hz.'),
  ('3  CLIP', '3 dB max (0 to 6)', 'Medium clipping (49% knee).'),
 ],
 m4=[
  ('1  COLOR', '1% max (0 to 2)', 'DIST 2 distortion, no compression. The amount is reached on the loudest peak and never goes past it.'),
  ('2  GLUE', '1 dB (0 to 2)', 'Attack 10 ms, Auto release, detection above 107 Hz.'),
  ('3  CLIP', '1 dB max (0 to 2)', 'Hard clipping (0% knee).'),
 ],
)
KB.update({'RMautobusComp': ("Un clic sur la valeur affichée ouvre aussi la saisie. Ctrl-clic sur INPUT GAIN revient à la valeur trouvée par le Learn. Les traits blancs suivent les mêmes règles : Shift, Ctrl-clic, molette, saisie.",
                             "Clicking the displayed value also opens the entry box. Ctrl-click INPUT GAIN to go back to the value found by Learn. The white lines follow the same rules: Shift, Ctrl-click, wheel, typing.")})
TM.update({'RMautobusComp': ('', '')})

if __name__ == '__main__':
    for lang in ('FR', 'EN'): print(build(BC, lang))
