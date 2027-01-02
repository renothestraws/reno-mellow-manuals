# Manuel RMautoguitarDyn (FR / EN)
# python3 make_manual_dyn10.py (dans plugins/) ; mise en page et textes communs de make_manual_dyn.py
from make_manual_dyn import install_fr, install_en, KB, TM, build

AG = dict(name='RMautoguitarDyn', img='rmautoguitardyn_drive.png', version='1.1')
AG['FR'] = dict(
 sub="Dynamique de guitare automatique : une écoute, six modules réglés tout seuls",
 cap="La façade de RMautoguitarDyn en mode DRIVE (rendu par le code du plug-in, couleur verte, après un Learn, sur un accord).",
 S=[
  ('1. Présentation', [
   "<b>RMautoguitarDyn</b> traite la dynamique d'une guitare sans qu'on ait à chercher un seuil. On choisit le mode, on clique sur <b>LEARN</b>, "
   "on joue, on clique sur <b>STOP</b> : le plug-in mesure la guitare et règle six modules à la suite.",
   "IMAGE",
   "Trois modes : <b>DRIVE</b> (guitare saturée, mode d'ouverture), <b>CLEAN</b> (guitare électrique claire) et <b>ACOUSTIC</b> (guitare acoustique). "
   "La façade est un rack 19 pouces, pensé pour le docker du bas de REAPER. <b>Latence nulle</b> : utilisable au mixage comme sur scène.",
  ]),
  ('2. Installation', install_fr('RMautoguitarDyn')),
  ('3. Le Learn, pas à pas', [
   "<b>1.</b> Choisissez le mode en haut de la façade. Tant qu'aucun Learn n'est fait, rien n'est traité et LEARN clignote. "
   "<b>2.</b> Cliquez sur <b>LEARN</b>, puis lancez la lecture ou jouez. "
   "<b>3.</b> Cliquez sur <b>STOP</b> après <b>15 secondes au moins</b>, et gardez la fenêtre du plug-in ouverte pendant le calcul.",
   "BUL:Jouez <b>un passage représentatif</b>, avec les passages doux, les plus forts et, en DRIVE, les palm mutes. Il faut au moins 3 secondes de jeu, "
   "sinon le Learn est refusé (<b>NOT ENOUGH GUITAR</b>), comme un Learn trop court (<b>TOO SHORT</b>), et l'ancien réglage est conservé.",
   "BUL:Laissez si possible <b>une seconde de vrai silence</b>, ampli ou préampli allumé : le bruit de fond y est mesuré. C'est facultatif, mais utile dès "
   "qu'il y a du souffle ou un buzz. S'il manque, la façade affiche <b>No silence heard: default close</b>.",
   "BUL:Durée utile : environ 2 min 10 à 48 kHz. Au-delà, la suite n'est pas analysée.",
   "BUL:<b>Refaire un Learn ne coupe pas le traitement</b> : les réglages en place continuent de travailler pendant l'analyse, puis glissent "
   "vers les nouveaux en une demi-seconde.",
   "BUL:Chaque mode garde son propre Learn et ses propres réglages. Tout est enregistré avec le projet. Après la mise à jour 1.0 vers 1.1, refaites un Learn en CLEAN et en ACOUSTIC : leur OPTO est recalé. DRIVE n'a pas changé.",
  ]),
  ('4. Réglages', ['TAB:ctl',
   "<b>Le trait blanc est un fader</b> : tirez-le de 0 (rien) jusqu'au double de la valeur d'origine. Les autres modules gardent leur propre cible, "
   "inutile de refaire un Learn. Ces commandes demandent un Learn (sinon : <b>LEARN FIRST</b>).",
  ]),
  ('5. Mode DRIVE', ['TAB:drv',
   "PALM agit par une cloche douce centrée sur 124 Hz et rend sa réduction courante : le jeu normal garde son timbre, seuls les graves les plus forts baissent. "
   "Si toute la prise est en palm mute, il réduit moins, pour ne pas amincir le son.",
  ]),
  ('6. Mode CLEAN', ["IMG:rmautoguitardyn_clean.png|Le mode CLEAN après un Learn.", 'TAB:cln']),
  ('7. Mode ACOUSTIC', ["IMG:rmautoguitardyn_acoustic.png|Le mode ACOUSTIC après un Learn. UPWARD affiche une remontée, donc un chiffre positif.", 'TAB:aco',
   "UPWARD s'adresse aux notes jouées le plus doucement, pas aux notes graves. Il s'éteint à l'approche du bruit de fond, pour ne pas remonter le souffle.",
  ]),
  ('8. Les seuils du module 1', [
   "L'ouverture est <b>fixe</b>, après INPUT GAIN tel que le Learn l'a placé : <b>−54 dBFS</b> en CLEAN et ACOUSTIC (36 dB sous le 0 VU, soit −18 dBFS), "
   "<b>−45 dBFS</b> en DRIVE (36 dB sous la crête la plus forte, placée à −9 dBFS).",
   "La fermeture est plus basse de 18 dB (24 dB en DRIVE), pour laisser mourir les notes. Si le bruit mesuré est plus haut, elle remonte 3 dB au-dessus de lui.",
  ]),
  ('9. Les niveaux et le mode LIVE', [
   "<b>Sortie</b> : en DRIVE et CLEAN, la guitare ressort <b>au même volume perçu qu'à l'entrée</b>, même quand on règle ou coupe un module. "
   "En ACOUSTIC, elle ressort 1,5 dB plus haut. Un écrêteur de sécurité à 0 dBFS, invisible et toujours actif, termine la chaîne.",
   "<b>INPUT GAIN</b> est placé par le Learn. Ensuite, il devient un potard « plus ou moins de compression », à volume presque constant. "
   "Ctrl-clic revient à la valeur du Learn.",
   "<b>LIVE</b> divise par deux (en dB) l'action de tous les modules, sans refaire de Learn, sauf CLIP et le GATE de DRIVE, qui restent entiers.",
   "La détection est commune aux deux canaux : l'image stéréo ne bouge pas.",
  ]),
  ('10. Souris et clavier', None),
  ('11. Questions fréquentes', [
   "QA:En DRIVE, le gate reste ouvert sur le souffle.|Le souffle dépasse le seuil d'ouverture, 36 dB sous la crête. Baissez le gain de l'ampli, ou coupez le souffle avant le plug-in.",
   "QA:J'entends encore du bruit entre les notes.|Refaites un Learn avec une seconde de vrai silence. En CLEAN et ACOUSTIC, tirez aussi le trait blanc de l'EXPANDER vers la droite.",
   "QA:Je veux moins de compression.|Allumez LIVE, baissez INPUT GAIN de quelques dB, ou tirez vers la gauche le trait blanc d'un module.",
   "QA:Les palm mutes sont encore trop gros.|Tirez le trait blanc de PALM vers la droite.",
   "QA:Le chiffre du FET dépasse sa valeur par moments.|C'est normal : la cible est celle des attaques courantes, les coups les plus forts vont au-delà.",
  ]),
 ],
 hd=('Nom', 'Valeur', 'Effet'),
 ctl=[
  ('Mode', 'CLEAN, DRIVE (déf.), ACOUSTIC', 'Choisit le type de guitare.'),
  ('LEARN / STOP', 'bouton', 'Lance et arrête l\'analyse (§ 3).'),
  ('INPUT GAIN', '−36 à +36 dB', 'Placé par le Learn ; ensuite, plus ou moins de compression (§ 9).'),
  ('OUTPUT VOLUME', '−24 à +24 dB (déf. 0)', 'Volume de sortie (§ 9).'),
  ('LIVE', 'on / off (déf. off)', 'Compression divisée par deux (§ 9).'),
  ('Nom d\'un module', 'double-clic', 'Coupe ou remet le module (grisé, OFF).'),
  ('Trait blanc', '0 à 2× l\'origine', 'Dose le module. Pas de trait sur le GATE de DRIVE.'),
 ],
 drv=[
  ('1  GATE', 'fermeture complète', 'Hard gate type RM1982Gate : coupe les bruits parasites entre les notes (§ 8).'),
  ('2  FET', '1 dB (0 à 2)', 'Type RM1176 en 4:1, avec sa saturation ANALOG.'),
  ('3  OPTO', '1 dB (0 à 2)', 'Type RM3A : lisse le niveau.'),
  ('4  PALM', '4,5 dB max (0 à 9)', 'Retient les graves (51 à 300 Hz) des palm mutes.'),
  ('5  BITE', '3 dB en moyenne (0 à 6)', 'Compresse la zone agressive, de 1,5 à 6,5 kHz, en 2:1. Jamais plus du double.'),
  ('6  CLIP', '1 dB max (0 à 2)', 'Soft clipper sur les crêtes les plus fortes.'),
 ],
 cln=[
  ('1  EXPANDER', '−9 dB (0 à 18)', 'Baisse le bruit de fond entre les notes (§ 8).'),
  ('2  FET', '3 dB (0 à 6)', 'Type RM1176 en 4:1 : 3 dB sur les attaques courantes.'),
  ('3  OPTO', '2 dB (0 à 4)', 'Type RM3A : lisse le niveau, 2 dB sur les notes courantes.'),
  ('4  LEVEL', '4,5 dB max (0 à 9)', 'Type RM1982comp en 1,2:1, très lent et très doux : rapproche les passages doux et forts.'),
  ('5  BITE', '3 dB (0 à 6)', 'Calme les attaques dures, de 1,5 à 6,5 kHz. Jamais plus du double.'),
  ('6  CLIP', '1,5 dB max (0 à 3)', 'Soft clipper sur les crêtes les plus fortes.'),
 ],
 aco=[
  ('1  EXPANDER', '−6 dB (0 à 12)', 'Baisse le bruit de fond entre les notes, en douceur (§ 8).'),
  ('2  FET', '3 dB (0 à 6)', 'Type RM1176 en 4:1 : 3 dB sur les attaques courantes.'),
  ('3  OPTO', '2 dB (0 à 4)', 'Type RM3A : lisse le niveau, 2 dB sur les notes courantes.'),
  ('4  UPWARD', '+3 dB max (0 à 6)', 'Remonte les notes jouées le plus doucement. Les autres ne bougent pas.'),
  ('5  BODY', '3 dB (0 à 6)', 'Retient la résonance de la caisse, de 73 à 400 Hz. Jamais plus du double.'),
  ('6  CLIP', '3 dB max (0 à 6)', 'Clipper plus franc, sur les crêtes les plus fortes.'),
 ],
)
AG['EN'] = dict(
 sub="Automatic guitar dynamics: listen once, six modules set themselves",
 cap="The RMautoguitarDyn panel in DRIVE mode (rendered from the plug-in code, green colour, after a Learn, on a chord).",
 S=[
  ('1. Overview', [
   "<b>RMautoguitarDyn</b> handles the dynamics of a guitar without a single threshold to find. Pick the mode, click <b>LEARN</b>, play, click "
   "<b>STOP</b>: the plug-in measures the guitar and sets six modules in a row.",
   "IMAGE",
   "Three modes: <b>DRIVE</b> (distorted guitar, the mode it opens in), <b>CLEAN</b> (clean electric guitar) and <b>ACOUSTIC</b> (acoustic guitar). "
   "The panel is a 19-inch rack made for REAPER's bottom docker. <b>Zero latency</b>: it works for mixing and on stage.",
  ]),
  ('2. Installation', install_en('RMautoguitarDyn')),
  ('3. Learn, step by step', [
   "<b>1.</b> Pick the mode at the top of the panel. Until a Learn is done nothing is processed, and LEARN blinks. "
   "<b>2.</b> Click <b>LEARN</b>, then start playback or play. "
   "<b>3.</b> Click <b>STOP</b> after <b>at least 15 seconds</b>, and keep the plug-in window open during the calculation.",
   "BUL:Play <b>a typical part</b>, with the soft passages, the loudest ones and, in DRIVE, the palm mutes. It needs at least 3 seconds of playing, "
   "otherwise Learn is refused (<b>NOT ENOUGH GUITAR</b>), as is a Learn that is too short (<b>TOO SHORT</b>), and the previous settings are kept.",
   "BUL:If you can, leave <b>one second of real silence</b>, with the amp or preamp on: that is where the background noise is measured. It is optional, but useful "
   "as soon as there is hiss or buzz. If it is missing, the panel shows <b>No silence heard: default close</b>.",
   "BUL:Useful length: about 2 min 10 at 48 kHz. Anything after that is not analyzed.",
   "BUL:<b>Learning again does not interrupt the processing</b>: the current settings keep working during the analysis, then glide to the new "
   "ones in half a second.",
   "BUL:Each mode keeps its own Learn and its own settings. Everything is saved with the project. After updating from 1.0 to 1.1, run Learn again in CLEAN and ACOUSTIC: their OPTO has been recalibrated. DRIVE is unchanged.",
  ]),
  ('4. Controls', ['TAB:ctl',
   "<b>The white line is a fader</b>: drag it from 0 (nothing) up to twice the original amount. The other modules keep their own target, "
   "no need to run Learn again. These controls need a Learn (otherwise: <b>LEARN FIRST</b>).",
  ]),
  ('5. DRIVE mode', ['TAB:drv',
   "PALM works through a gentle bell centred on 124 Hz and gives back its usual reduction: normal playing keeps its tone, only the loudest lows come down. "
   "If the whole take is palm-muted it reduces less, so the sound does not get thin.",
  ]),
  ('6. CLEAN mode', ["IMG:rmautoguitardyn_clean.png|CLEAN mode after a Learn.", 'TAB:cln']),
  ('7. ACOUSTIC mode', ["IMG:rmautoguitardyn_acoustic.png|ACOUSTIC mode after a Learn. UPWARD shows a boost, hence a positive figure.", 'TAB:aco',
   "UPWARD is about the notes played most softly, not the low-pitched ones. It fades out near the background noise, so the hiss is not raised.",
  ]),
  ('8. The thresholds of module 1', [
   "The opening level is <b>fixed</b>, after INPUT GAIN as set by Learn: <b>−54 dBFS</b> in CLEAN and ACOUSTIC (36 dB below 0 VU, which is −18 dBFS), "
   "<b>−45 dBFS</b> in DRIVE (36 dB below the loudest peak, placed at −9 dBFS).",
   "The closing level is 18 dB lower (24 dB in DRIVE), so the notes can die away. If the measured noise is higher, it moves up to 3 dB above the noise.",
  ]),
  ('9. Levels and LIVE mode', [
   "<b>Output</b>: in DRIVE and CLEAN, the guitar comes out <b>at the same perceived volume as it went in</b>, even when you adjust or switch off a module. "
   "In ACOUSTIC it comes out 1.5 dB louder. An invisible, always-on safety clipper at 0 dBFS ends the chain.",
   "<b>INPUT GAIN</b> is set by Learn. After that it becomes a « more or less compression » knob, at almost constant volume. "
   "Ctrl-click goes back to the learned value.",
   "<b>LIVE</b> halves (in dB) the action of every module, with no new Learn, except CLIP and the DRIVE GATE, which stay full.",
   "Detection is shared by both channels: the stereo image does not move.",
  ]),
  ('10. Mouse and keyboard', None),
  ('11. FAQ', [
   "QA:In DRIVE, the gate stays open on the hiss.|The hiss is above the opening level, 36 dB below the peak. Turn the amp gain down, or remove the hiss before the plug-in.",
   "QA:I still hear noise between the notes.|Run Learn again with one second of real silence. In CLEAN and ACOUSTIC, also drag the EXPANDER white line to the right.",
   "QA:I want less compression.|Turn LIVE on, turn INPUT GAIN down a few dB, or drag a module's white line to the left.",
   "QA:The palm mutes are still too big.|Drag the PALM white line to the right.",
   "QA:The FET figure sometimes goes past its value.|That is normal: the target is for typical attacks, the hardest hits go further.",
  ]),
 ],
 hd=('Name', 'Value', 'Effect'),
 ctl=[
  ('Mode', 'CLEAN, DRIVE (def.), ACOUSTIC', 'Pick the type of guitar.'),
  ('LEARN / STOP', 'button', 'Starts and stops the analysis (§ 3).'),
  ('INPUT GAIN', '−36 to +36 dB', 'Set by Learn; then, more or less compression (§ 9).'),
  ('OUTPUT VOLUME', '−24 to +24 dB (def. 0)', 'Output volume (§ 9).'),
  ('LIVE', 'on / off (def. off)', 'Half the compression (§ 9).'),
  ('Module name', 'double-click', 'Switches the module off or on (greyed out, OFF).'),
  ('White line', '0 to 2× the original', 'Sets the module amount. No line on the DRIVE GATE.'),
 ],
 drv=[
  ('1  GATE', 'closes fully', 'RM1982Gate type hard gate: cuts unwanted noise between the notes (§ 8).'),
  ('2  FET', '1 dB (0 to 2)', 'RM1176 type in 4:1, with its ANALOG saturation.'),
  ('3  OPTO', '1 dB (0 to 2)', 'RM3A type: smooths the level.'),
  ('4  PALM', '4.5 dB max (0 to 9)', 'Holds back the lows (51 to 300 Hz) of palm mutes.'),
  ('5  BITE', '3 dB on average (0 to 6)', 'Compresses the harsh range, 1.5 to 6.5 kHz, at 2:1. Never more than twice that.'),
  ('6  CLIP', '1 dB max (0 to 2)', 'Soft clipper on the loudest peaks.'),
 ],
 cln=[
  ('1  EXPANDER', '−9 dB (0 to 18)', 'Lowers the background noise between the notes (§ 8).'),
  ('2  FET', '3 dB (0 to 6)', 'RM1176 type in 4:1: 3 dB on typical attacks.'),
  ('3  OPTO', '2 dB (0 to 4)', 'RM3A type: smooths the level, 2 dB on typical notes.'),
  ('4  LEVEL', '4.5 dB max (0 to 9)', 'RM1982comp type at 1.2:1, very slow and gentle: brings soft and loud passages closer.'),
  ('5  BITE', '3 dB (0 to 6)', 'Calms hard attacks, 1.5 to 6.5 kHz. Never more than twice that.'),
  ('6  CLIP', '1.5 dB max (0 to 3)', 'Soft clipper on the loudest peaks.'),
 ],
 aco=[
  ('1  EXPANDER', '−6 dB (0 to 12)', 'Gently lowers the background noise between the notes (§ 8).'),
  ('2  FET', '3 dB (0 to 6)', 'RM1176 type in 4:1: 3 dB on typical attacks.'),
  ('3  OPTO', '2 dB (0 to 4)', 'RM3A type: smooths the level, 2 dB on typical notes.'),
  ('4  UPWARD', '+3 dB max (0 to 6)', 'Raises the notes played most softly. The others do not move.'),
  ('5  BODY', '3 dB (0 to 6)', 'Holds back the resonance of the body, 73 to 400 Hz. Never more than twice that.'),
  ('6  CLIP', '3 dB max (0 to 6)', 'Firmer clipper, on the loudest peaks.'),
 ],
)
KB.update({'RMautoguitarDyn': ("Un clic sur la valeur affichée ouvre aussi la saisie. Ctrl-clic sur INPUT GAIN revient à la valeur trouvée par le Learn. Les traits blancs suivent les mêmes règles : Shift, Ctrl-clic, molette, saisie.",
                               "Clicking the displayed value also opens the entry box. Ctrl-click INPUT GAIN to go back to the value found by Learn. The white lines follow the same rules: Shift, Ctrl-click, wheel, typing.")})
TM.update({'RMautoguitarDyn': ('', '')})

if __name__ == '__main__':
    for lang in ('FR', 'EN'): print(build(AG, lang))
