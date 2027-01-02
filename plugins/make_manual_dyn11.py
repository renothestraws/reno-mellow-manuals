# Manuel RMautoallDyn (FR / EN)
# python3 make_manual_dyn11.py (dans plugins/) ; mise en page et textes communs de make_manual_dyn.py
from make_manual_dyn import install_fr, install_en, KB, TM, build

AA = dict(name='RMautoallDyn', img='rmautoalldyn.png', version='1.1')
AA['FR'] = dict(
 sub="Dynamique automatique pour toutes les sources : une écoute, six modules réglés tout seuls",
 cap="La façade de RMautoallDyn (rendu par le code du plug-in, couleur verte, après un Learn, sur un piano avec un kick en sidechain).",
 S=[
  ('1. Présentation', [
   "<b>RMautoallDyn</b> est le plug-in passe-partout de la série automatique : claviers, piano, synthés, cordes, cuivres, percussions, boucles, bus. "
   "On clique sur <b>LEARN</b>, on joue, on clique sur <b>STOP</b> : il mesure la piste et règle six modules à la suite.",
   "IMAGE",
   "Pour une voix, une batterie, une basse ou une guitare, RMautovoxComp, RMautodrumDyn, RMautobassDyn et RMautoguitarDyn sont plus spécialisés. "
   "La façade est un rack 19 pouces, pensé pour le docker du bas de REAPER. <b>Latence nulle</b> : utilisable au mixage comme sur scène.",
  ]),
  ('2. Installation', install_fr('RMautoallDyn')),
  ('3. Le Learn, pas à pas', [
   "<b>1.</b> Tant qu'aucun Learn n'est fait, rien n'est traité et LEARN clignote. Si vous voulez le sidechain, branchez d'abord le kick (§ 6). "
   "<b>2.</b> Cliquez sur <b>LEARN</b>, puis lancez la lecture ou jouez. "
   "<b>3.</b> Cliquez sur <b>STOP</b> après <b>15 secondes au moins</b>, et gardez la fenêtre du plug-in ouverte pendant le calcul.",
   "BUL:Jouez <b>un passage représentatif</b>, avec les moments doux et les plus forts. Il faut au moins 3 secondes de jeu, "
   "sinon le Learn est refusé (<b>NOT ENOUGH SIGNAL</b>), comme un Learn trop court (<b>TOO SHORT</b>), et l'ancien réglage est conservé.",
   "BUL:Laissez si possible <b>une seconde de vrai silence</b> : le bruit de fond y est mesuré. C'est facultatif, mais utile dès "
   "qu'il y a du souffle. S'il manque, la façade affiche <b>No silence heard: default close</b>.",
   "BUL:Durée utile : environ 2 min 10 à 48 kHz. Au-delà, la suite n'est pas analysée.",
   "BUL:<b>Refaire un Learn ne coupe pas le traitement</b> : les réglages en place continuent de travailler pendant l'analyse, puis glissent "
   "vers les nouveaux en une demi-seconde.",
   "BUL:Tout est enregistré avec le projet. Après la mise à jour 1.0 vers 1.1, refaites un Learn : l'OPTO est recalé.",
  ]),
  ('4. Réglages', ['TAB:ctl',
   "<b>Le trait blanc est un fader</b> : tirez-le de 0 (rien) jusqu'au double de la valeur d'origine. Les autres modules gardent leur propre cible, "
   "inutile de refaire un Learn. Ces commandes demandent un Learn (sinon : <b>LEARN FIRST</b>).",
  ]),
  ('5. Les six modules', ['TAB:mod',
   "L'EXPANDER s'ouvre à un niveau <b>fixe</b>, après INPUT GAIN tel que le Learn l'a placé : <b>−54 dBFS</b> (36 dB sous le 0 VU, soit −18 dBFS). "
   "Il se ferme 18 dB plus bas, pour laisser mourir les notes ; si le bruit mesuré est plus haut, la fermeture remonte 3 dB au-dessus de lui.",
  ]),
  ('6. Le sidechain du kick', [
   "Le module 5 baisse le grave de la piste, sous 220 Hz environ, à chaque coup de kick : le kick garde sa place, le médium et l'aigu ne bougent pas. "
   "Sans kick, il ne fait rien et n'altère pas le son. Il est facultatif.",
   "<b>1.</b> Dans REAPER, tirez un envoi (<i>send</i>) de la piste du kick vers la piste du plug-in. "
   "<b>2.</b> Dans les réglages de cet envoi, choisissez <b>3/4</b> comme canaux d'arrivée. "
   "<b>3.</b> Faites le <b>LEARN avec le kick qui joue</b> : son seuil est calé à ce moment-là, au-dessus de la repisse.",
   "BUL:<b>NO INPUT</b> : aucun kick n'arrive sur les canaux 3/4 pour l'instant.",
   "BUL:<b>LEARN</b> en rouge : un kick arrive, mais il manquait (ou était trop rare) pendant le Learn. Refaites un Learn avec lui.",
   "BUL:Le creux n'est pas compensé en volume : c'est la place laissée au kick.",
  ]),
  ('7. Les niveaux et le mode LIVE', [
   "<b>Sortie</b> : la piste ressort <b>au même volume perçu qu'à l'entrée</b> (hors creux du sidechain), même quand on règle ou coupe un module. "
   "Un écrêteur de sécurité à 0 dBFS, invisible et toujours actif, termine la chaîne.",
   "<b>INPUT GAIN</b> est placé par le Learn. Ensuite, il devient un potard « plus ou moins de compression », à volume presque constant. "
   "Ctrl-clic revient à la valeur du Learn.",
   "<b>LIVE</b> divise par deux (en dB) l'action de tous les modules, sans refaire de Learn, sauf CLIP, qui reste entier.",
   "La détection est commune aux deux canaux : l'image stéréo ne bouge pas.",
  ]),
  ('8. Souris et clavier', None),
  ('9. Questions fréquentes', [
   "QA:Je veux moins de compression.|Allumez LIVE, baissez INPUT GAIN de quelques dB, ou tirez vers la gauche le trait blanc d'un module.",
   "QA:Le chiffre de l'OPTO ou du FET dépasse sa valeur par moments.|C'est normal : la cible est celle du jeu courant, les notes les plus fortes vont au-delà.",
   "QA:Le sidechain creuse trop.|Tirez le trait blanc de SIDECHAIN vers la gauche, ou double-cliquez sur son nom pour le couper.",
   "QA:J'entends encore du bruit entre les notes.|Refaites un Learn avec une seconde de vrai silence, puis tirez le trait blanc de l'EXPANDER vers la droite.",
   "QA:La fin des notes ou des réverbes disparaît.|Tirez le trait blanc de l'EXPANDER vers la gauche, ou coupez-le.",
  ]),
 ],
 hd=('Nom', 'Valeur', 'Effet'),
 ctl=[
  ('LEARN / STOP', 'bouton', 'Lance et arrête l\'analyse (§ 3).'),
  ('INPUT GAIN', '−36 à +36 dB', 'Placé par le Learn ; ensuite, plus ou moins de compression (§ 7).'),
  ('OUTPUT VOLUME', '−24 à +24 dB (déf. 0)', 'Volume de sortie (§ 7).'),
  ('LIVE', 'on / off (déf. off)', 'Compression divisée par deux (§ 7).'),
  ('Nom d\'un module', 'double-clic', 'Coupe ou remet le module (grisé, OFF).'),
  ('Trait blanc', '0 à 2× l\'origine', 'Dose le module.'),
 ],
 mod=[
  ('1  EXPANDER', '−9 dB (0 à 18)', 'Type RM1982Gate : baisse le bruit de fond entre les notes.'),
  ('2  FET', '3 dB (0 à 6)', 'Type RM1176 en 4:1 : 3 dB sur les attaques courantes.'),
  ('3  OPTO', '2 dB (0 à 4)', 'Type RM3A : lisse le niveau, 2 dB sur les notes courantes.'),
  ('4  LEVEL', '4,5 dB max (0 à 9)', 'Type RM1982comp en 1,2:1, très lent et très doux : rapproche les passages doux et forts.'),
  ('5  SIDECHAIN', '4,5 dB max (0 à 9)', 'Fait de la place au kick dans le grave, sous 220 Hz (§ 6).'),
  ('6  CLIP', '1,5 dB max (0 à 3)', 'Soft clipper sur les crêtes les plus fortes.'),
 ],
)
AA['EN'] = dict(
 sub="Automatic dynamics for any source: listen once, six modules set themselves",
 cap="The RMautoallDyn panel (rendered from the plug-in code, green colour, after a Learn, on a piano with a kick in the sidechain).",
 S=[
  ('1. Overview', [
   "<b>RMautoallDyn</b> is the all-rounder of the automatic series: keys, piano, synths, strings, brass, percussion, loops, buses. "
   "Click <b>LEARN</b>, play, click <b>STOP</b>: it measures the track and sets six modules in a row.",
   "IMAGE",
   "For vocals, drums, bass or guitar, RMautovoxComp, RMautodrumDyn, RMautobassDyn and RMautoguitarDyn are more specialised. "
   "The panel is a 19-inch rack made for REAPER's bottom docker. <b>Zero latency</b>: it works for mixing and on stage.",
  ]),
  ('2. Installation', install_en('RMautoallDyn')),
  ('3. Learn, step by step', [
   "<b>1.</b> Until a Learn is done nothing is processed, and LEARN blinks. If you want the sidechain, connect the kick first (§ 6). "
   "<b>2.</b> Click <b>LEARN</b>, then start playback or play. "
   "<b>3.</b> Click <b>STOP</b> after <b>at least 15 seconds</b>, and keep the plug-in window open during the calculation.",
   "BUL:Play <b>a typical part</b>, with the soft moments and the loudest ones. It needs at least 3 seconds of playing, "
   "otherwise Learn is refused (<b>NOT ENOUGH SIGNAL</b>), as is a Learn that is too short (<b>TOO SHORT</b>), and the previous settings are kept.",
   "BUL:If you can, leave <b>one second of real silence</b>: that is where the background noise is measured. It is optional, but useful "
   "as soon as there is hiss. If it is missing, the panel shows <b>No silence heard: default close</b>.",
   "BUL:Useful length: about 2 min 10 at 48 kHz. Anything after that is not analyzed.",
   "BUL:<b>Learning again does not interrupt the processing</b>: the current settings keep working during the analysis, then glide to the new "
   "ones in half a second.",
   "BUL:Everything is saved with the project. After updating from 1.0 to 1.1, run Learn again: the OPTO has been recalibrated.",
  ]),
  ('4. Controls', ['TAB:ctl',
   "<b>The white line is a fader</b>: drag it from 0 (nothing) up to twice the original amount. The other modules keep their own target, "
   "no need to run Learn again. These controls need a Learn (otherwise: <b>LEARN FIRST</b>).",
  ]),
  ('5. The six modules', ['TAB:mod',
   "The EXPANDER opens at a <b>fixed</b> level, after INPUT GAIN as set by Learn: <b>−54 dBFS</b> (36 dB below 0 VU, which is −18 dBFS). "
   "It closes 18 dB lower, so the notes can die away; if the measured noise is higher, the closing level moves up to 3 dB above the noise.",
  ]),
  ('6. The kick sidechain', [
   "Module 5 lowers the low end of the track, below about 220 Hz, on every kick: the kick keeps its room, the mids and highs do not move. "
   "Without a kick it does nothing and leaves the sound untouched. It is optional.",
   "<b>1.</b> In REAPER, create a send from the kick track to the track that holds the plug-in. "
   "<b>2.</b> In the settings of that send, pick <b>3/4</b> as the destination channels. "
   "<b>3.</b> Run <b>LEARN with the kick playing</b>: its threshold is set at that moment, above the bleed.",
   "BUL:<b>NO INPUT</b>: no kick is reaching channels 3/4 right now.",
   "BUL:<b>LEARN</b> in red: a kick is coming in, but it was missing (or too rare) during Learn. Run Learn again with it.",
   "BUL:The dip is not made up in volume: it is the room left for the kick.",
  ]),
  ('7. Levels and LIVE mode', [
   "<b>Output</b>: the track comes out <b>at the same perceived volume as it went in</b> (apart from the sidechain dip), even when you adjust or switch off a module. "
   "An invisible, always-on safety clipper at 0 dBFS ends the chain.",
   "<b>INPUT GAIN</b> is set by Learn. After that it becomes a « more or less compression » knob, at almost constant volume. "
   "Ctrl-click goes back to the learned value.",
   "<b>LIVE</b> halves (in dB) the action of every module, with no new Learn, except CLIP, which stays full.",
   "Detection is shared by both channels: the stereo image does not move.",
  ]),
  ('8. Mouse and keyboard', None),
  ('9. FAQ', [
   "QA:I want less compression.|Turn LIVE on, turn INPUT GAIN down a few dB, or drag a module's white line to the left.",
   "QA:The OPTO or FET figure sometimes goes past its value.|That is normal: the target is for typical playing, the loudest notes go further.",
   "QA:The sidechain dips too much.|Drag the SIDECHAIN white line to the left, or double-click its name to switch it off.",
   "QA:I still hear noise between the notes.|Run Learn again with one second of real silence, then drag the EXPANDER white line to the right.",
   "QA:The tails of notes or reverbs disappear.|Drag the EXPANDER white line to the left, or switch it off.",
  ]),
 ],
 hd=('Name', 'Value', 'Effect'),
 ctl=[
  ('LEARN / STOP', 'button', 'Starts and stops the analysis (§ 3).'),
  ('INPUT GAIN', '−36 to +36 dB', 'Set by Learn; then, more or less compression (§ 7).'),
  ('OUTPUT VOLUME', '−24 to +24 dB (def. 0)', 'Output volume (§ 7).'),
  ('LIVE', 'on / off (def. off)', 'Half the compression (§ 7).'),
  ('Module name', 'double-click', 'Switches the module off or on (greyed out, OFF).'),
  ('White line', '0 to 2× the original', 'Sets the module amount.'),
 ],
 mod=[
  ('1  EXPANDER', '−9 dB (0 to 18)', 'RM1982Gate type: lowers the background noise between the notes.'),
  ('2  FET', '3 dB (0 to 6)', 'RM1176 type in 4:1: 3 dB on typical attacks.'),
  ('3  OPTO', '2 dB (0 to 4)', 'RM3A type: smooths the level, 2 dB on typical notes.'),
  ('4  LEVEL', '4.5 dB max (0 to 9)', 'RM1982comp type at 1.2:1, very slow and gentle: brings soft and loud passages closer.'),
  ('5  SIDECHAIN', '4.5 dB max (0 to 9)', 'Makes room for the kick in the low end, below 220 Hz (§ 6).'),
  ('6  CLIP', '1.5 dB max (0 to 3)', 'Soft clipper on the loudest peaks.'),
 ],
)
KB.update({'RMautoallDyn': ("Un clic sur la valeur affichée ouvre aussi la saisie. Ctrl-clic sur INPUT GAIN revient à la valeur trouvée par le Learn. Les traits blancs suivent les mêmes règles : Shift, Ctrl-clic, molette, saisie.",
                            "Clicking the displayed value also opens the entry box. Ctrl-click INPUT GAIN to go back to the value found by Learn. The white lines follow the same rules: Shift, Ctrl-click, wheel, typing.")})
TM.update({'RMautoallDyn': ('', '')})

if __name__ == '__main__':
    for lang in ('FR', 'EN'): print(build(AA, lang))
