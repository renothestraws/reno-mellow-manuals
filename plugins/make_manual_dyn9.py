# Manuel RMautobassDyn (FR / EN)
# python3 make_manual_dyn9.py (dans plugins/) ; mise en page et textes communs de make_manual_dyn.py
from make_manual_dyn import install_fr, install_en, KB, TM, build

AB = dict(name='RMautobassDyn', img='rmautobassdyn_instrument.png', version='1.1')
AB['FR'] = dict(
 sub="Dynamique de basse automatique : une écoute, six modules réglés tout seuls",
 cap="La façade de RMautobassDyn en mode INSTRUMENT (rendu par le code du plug-in, couleur verte, après un Learn, sur une note).",
 S=[
  ('1. Présentation', [
   "<b>RMautobassDyn</b> traite la dynamique d'une basse sans qu'on ait à chercher un seuil. On choisit le mode, on clique sur <b>LEARN</b>, "
   "on joue, on clique sur <b>STOP</b> : le plug-in mesure le niveau habituel de la basse et règle six modules à la suite.",
   "IMAGE",
   "Deux modes : <b>INSTRUMENT</b> (basse électrique, prise directe ou ampli) et <b>SYNTH</b> (basse synthé). "
   "La façade est un rack 19 pouces, pensé pour le docker du bas de REAPER. <b>Latence nulle</b> : utilisable au mixage comme sur scène.",
  ]),
  ('2. Installation', install_fr('RMautobassDyn')),
  ('3. Le Learn, pas à pas', [
   "<b>1.</b> Choisissez le mode en haut de la façade. Tant qu'aucun Learn n'est fait, rien n'est traité et LEARN clignote. "
   "<b>2.</b> Cliquez sur <b>LEARN</b>, puis lancez la lecture ou jouez. "
   "<b>3.</b> Cliquez sur <b>STOP</b> après <b>15 secondes au moins</b>. Le calcul prend en général quelques secondes.",
   "BUL:Jouez <b>un passage représentatif</b>, avec des notes douces et des notes fortes. Il faut au moins 3 secondes de jeu, sinon le Learn est refusé "
   "(<b>NOT ENOUGH BASS</b>), comme un Learn trop court (<b>TOO SHORT</b>), et l'ancien réglage est conservé.",
   "BUL:En INSTRUMENT, laissez aussi <b>2 à 3 secondes sans jouer</b>, ampli ou préampli allumé : c'est là que le bruit de fond est mesuré. "
   "S'il manque, la façade affiche <b>No silence heard: learn again</b>.",
   "BUL:Pour utiliser le SIDECHAIN, <b>le kick doit jouer pendant le Learn</b> (§ 7).",
   "BUL:Durée utile : environ 2 min 25 à 48 kHz. Au-delà, la suite n'est pas analysée.",
   "BUL:<b>Refaire un Learn ne coupe pas le traitement</b> : les réglages en place continuent de travailler pendant l'analyse, puis glissent "
   "vers les nouveaux en une demi-seconde.",
   "BUL:Chaque mode garde son propre Learn et ses propres réglages. Tout est enregistré avec le projet.",
  ]),
  ('4. Réglages', ['TAB:ctl',
   "<b>Le trait blanc est un fader</b> : tirez-le de 0 (rien) jusqu'au double de la valeur d'origine. Les autres modules gardent leur propre cible, "
   "inutile de refaire un Learn. Ces commandes demandent un Learn (sinon : <b>LEARN FIRST</b>).",
  ]),
  ('5. Mode INSTRUMENT', ['TAB:inst',
   "Le <b>niveau nominal</b> est le niveau médian de la basse pendant qu'elle joue, silences exclus. Les réductions indiquées pour OPTO et DUAL BAND "
   "sont celles de ce niveau : une note plus forte compresse plus, une note douce moins.",
  ]),
  ('6. Mode SYNTH', [
   "IMG:rmautobassdyn_synth.png|Le mode SYNTH après un Learn, SIDEKICK allumé au 1/4.",
   "Les modules OPTO, SIDECHAIN et CLIP sont ceux du mode INSTRUMENT. Les autres changent :", 'TAB:syn',
   "<b>SIDEKICK est éteint par défaut</b>, même après un Learn : double-cliquez sur son nom pour l'allumer, puis cliquez sur 1/2, 1/4 ou 1/8. Il suit la position du "
   "projet pendant la lecture. Son effet est appliqué après les compresseurs, pour qu'ils ne comblent pas le creux.",
  ]),
  ('7. Le sidechain du kick', [
   "Le module 5 baisse la basse à chaque coup de kick, <b>seulement sous 220 Hz</b> : le kick passe, le reste de la basse ne pompe pas.",
   "BUL:Réglez la piste de basse sur <b>4 canaux</b> (bouton Route de la piste).",
   "BUL:Envoyez la piste du kick vers la basse, <b>canaux 3/4</b> à l'arrivée.",
   "BUL:Faites un Learn pendant que le kick et la basse jouent. Le seuil se place au-dessus de la repisse.",
   "BUL:<b>NO INPUT</b> : rien n'arrive sur 3/4, le module ne fait rien. <b>LEARN</b> : le kick arrive mais il manquait au dernier Learn, refaites-en un.",
  ]),
  ('8. Les niveaux et le mode LIVE', [
   "<b>Sortie</b> : la basse ressort <b>au même volume perçu qu'à l'entrée</b>, même quand on règle ou coupe OPTO ou DUAL BAND. DUAL BAND "
   "rend au grave ce que la compression lui prend : le timbre reste le même. On compare donc avec le bypass sans être trompé par le niveau. SIDECHAIN et SIDEKICK ne sont pas compensés.",
   "Les <b>crêtes</b> peuvent sortir quelques dB plus haut qu'à l'entrée. Sur une piste déjà proche de 0 dBFS, baissez OUTPUT VOLUME. Un écrêteur de "
   "sécurité à 0 dBFS, invisible et toujours actif, termine la chaîne.",
   "<b>INPUT GAIN</b> est placé par le Learn. Ensuite, il devient un potard « plus ou moins de compression », à volume presque constant. "
   "Ctrl-clic revient à la valeur du Learn.",
   "<b>LIVE</b> divise par deux (en dB) OPTO, la compression du grave de DUAL BAND et SIDECHAIN, sans refaire de Learn. Le reste demeure entier.",
  ]),
  ('9. Souris et clavier', None),
  ('10. Questions fréquentes', [
   "QA:J'entends encore du souffle ou un buzz entre les notes.|Refaites un Learn avec 3 secondes de silence, ou tirez le trait blanc de l'EXPANDER vers la droite.",
   "QA:Je veux moins de compression.|Allumez LIVE, baissez INPUT GAIN de quelques dB, ou tirez vers la gauche le trait blanc d'un module.",
   "QA:L'attaque est trop adoucie.|En INSTRUMENT, coupez PICKGUARD d'un double-clic. En SYNTH, baissez le trait blanc de DUAL BAND.",
   "QA:Le son pompe en rythme.|C'est SIDEKICK : double-cliquez sur son nom pour le couper.",
  ]),
 ],
 hd=('Nom', 'Valeur', 'Effet'),
 ctl=[
  ('Mode', 'INSTRUMENT, SYNTH', 'Choisit le type de basse.'),
  ('LEARN / STOP', 'bouton', 'Lance et arrête l\'analyse (§ 3).'),
  ('INPUT GAIN', '−36 à +36 dB', 'Placé par le Learn ; ensuite, plus ou moins de compression (§ 8).'),
  ('OUTPUT VOLUME', '−24 à +24 dB (déf. 0)', 'Volume de sortie ; 0 = même volume perçu qu\'à l\'entrée.'),
  ('LIVE', 'on / off (déf. off)', 'Compression divisée par deux (§ 8).'),
  ('Nom d\'un module', 'double-clic', 'Coupe ou remet le module (grisé, OFF).'),
  ('Trait blanc', '0 à 2× l\'origine', 'Dose le module. Pas de trait sur PICKGUARD, BASS CENTER et SIDEKICK.'),
 ],
 inst=[
  ('1  EXPANDER', '−18 dB (0 à 36)', 'Baisse le bruit de fond entre les notes. Il se referme juste au-dessus du bruit mesuré, pour laisser vivre le sustain.'),
  ('2  PICKGUARD', 'attack −36 %, sustain +16 %', 'Adoucit le coup de médiator et soutient la note (RM1982Transient).'),
  ('3  OPTO', '2,5 dB (0 à 5)', 'Compresseur type RMEL8 en 10:1 Opto : tient le niveau en permanence.'),
  ('4  DUAL BAND', '4,5 dB (0 à 9)', 'Sous 220 Hz, compresseur RMS type RM1982comp. Au-dessus, saturation de bande très légère. Un seul réglage pour les deux ; la barre montre le grave, dont le niveau est rattrapé.'),
  ('5  SIDECHAIN', '4,5 dB (0 à 9)', 'Le kick (canaux 3/4) baisse la basse sous 220 Hz (§ 7).'),
  ('6  CLIP', '2 dB (0 à 4)', 'Soft clipper sur les attaques les plus fortes.'),
 ],
 syn=[
  ('1  BASS CENTER', 'sous 80 Hz', 'Rend le grave mono en retirant le side. La barre montre la part de stéréo retirée.'),
  ('2  SIDEKICK', '1/2, 1/4 (déf.), 1/8', 'Ducking calé sur le tempo. Éteint par défaut.'),
  ('4  DUAL BAND', '4,5 dB (0 à 9)', 'Le même compresseur sous 220 Hz. Au-dessus, un transient designer réduit l\'attaque (4 dB, 8 à fond).'),
 ],
)
AB['EN'] = dict(
 sub="Automatic bass dynamics: listen once, six modules set themselves",
 cap="The RMautobassDyn panel in INSTRUMENT mode (rendered from the plug-in code, green colour, after a Learn, on a note).",
 S=[
  ('1. Overview', [
   "<b>RMautobassDyn</b> handles the dynamics of a bass without a single threshold to find. Pick the mode, click <b>LEARN</b>, play, click "
   "<b>STOP</b>: the plug-in measures the usual level of the bass and sets six modules in a row.",
   "IMAGE",
   "Two modes: <b>INSTRUMENT</b> (electric bass, DI or amp) and <b>SYNTH</b> (synth bass). "
   "The panel is a 19-inch rack made for REAPER's bottom docker. <b>Zero latency</b>: it works for mixing and on stage.",
  ]),
  ('2. Installation', install_en('RMautobassDyn')),
  ('3. Learn, step by step', [
   "<b>1.</b> Pick the mode at the top of the panel. Until a Learn is done nothing is processed, and LEARN blinks. "
   "<b>2.</b> Click <b>LEARN</b>, then start playback or play. "
   "<b>3.</b> Click <b>STOP</b> after <b>at least 15 seconds</b>. The calculation usually takes a few seconds.",
   "BUL:Play <b>a typical part</b>, with soft and loud notes. It needs at least 3 seconds of playing, otherwise Learn is refused "
   "(<b>NOT ENOUGH BASS</b>), as is a Learn that is too short (<b>TOO SHORT</b>), and the previous settings are kept.",
   "BUL:In INSTRUMENT mode, also leave <b>2 to 3 seconds without playing</b>, with the amp or preamp on: that is where the background noise is measured. "
   "If it is missing, the panel shows <b>No silence heard: learn again</b>.",
   "BUL:To use the SIDECHAIN, <b>the kick must play during Learn</b> (§ 7).",
   "BUL:Useful length: about 2 min 25 at 48 kHz. Anything after that is not analyzed.",
   "BUL:<b>Learning again does not interrupt the processing</b>: the current settings keep working during the analysis, then glide to the new "
   "ones in half a second.",
   "BUL:Each mode keeps its own Learn and its own settings. Everything is saved with the project.",
  ]),
  ('4. Controls', ['TAB:ctl',
   "<b>The white line is a fader</b>: drag it from 0 (nothing) up to twice the original amount. The other modules keep their own target, "
   "no need to run Learn again. These controls need a Learn (otherwise: <b>LEARN FIRST</b>).",
  ]),
  ('5. INSTRUMENT mode', ['TAB:inst',
   "The <b>nominal level</b> is the median level of the bass while it plays, silences excluded. The reductions given for OPTO and DUAL BAND are those "
   "at that level: a louder note is compressed more, a soft one less.",
  ]),
  ('6. SYNTH mode', [
   "IMG:rmautobassdyn_synth.png|SYNTH mode after a Learn, with SIDEKICK on at 1/4.",
   "OPTO, SIDECHAIN and CLIP are the same as in INSTRUMENT mode. The others change:", 'TAB:syn',
   "<b>SIDEKICK is off by default</b>, even after a Learn: double-click its name to switch it on, then click 1/2, 1/4 or 1/8. It follows the project position "
   "during playback. Its effect is applied after the compressors, so that they do not fill the gap.",
  ]),
  ('7. The kick sidechain', [
   "Module 5 lowers the bass on every kick hit, <b>only below 220 Hz</b>: the kick gets through and the rest of the bass does not pump.",
   "BUL:Set the bass track to <b>4 channels</b> (the track's Route button).",
   "BUL:Send the kick track to the bass track, arriving on <b>channels 3/4</b>.",
   "BUL:Run Learn while both kick and bass play. The threshold is set above the bleed.",
   "BUL:<b>NO INPUT</b>: nothing arrives on 3/4, the module does nothing. <b>LEARN</b>: the kick is there but was missing from the last Learn, run it again.",
  ]),
  ('8. Levels and LIVE mode', [
   "<b>Output</b>: the bass comes out <b>at the same perceived volume as it went in</b>, even when you adjust or switch off OPTO or DUAL BAND. DUAL BAND "
   "gives the low band back what compression takes away, so the tone stays the same. You can compare with bypass without being fooled by the level. SIDECHAIN and SIDEKICK are not compensated.",
   "<b>Peaks</b> can come out a few dB higher than the input. On a track already close to 0 dBFS, turn OUTPUT VOLUME down. An invisible, always-on "
   "safety clipper at 0 dBFS ends the chain.",
   "<b>INPUT GAIN</b> is set by Learn. After that it becomes a « more or less compression » knob, at almost constant volume. "
   "Ctrl-click goes back to the learned value.",
   "<b>LIVE</b> halves (in dB) OPTO, the low-band compression of DUAL BAND and SIDECHAIN, with no new Learn. Everything else stays full.",
  ]),
  ('9. Mouse and keyboard', None),
  ('10. FAQ', [
   "QA:I still hear hiss or a buzz between the notes.|Run Learn again with 3 seconds of silence, or drag the EXPANDER white line to the right (36 dB at most).",
   "QA:I want less compression.|Turn LIVE on, turn INPUT GAIN down a few dB, or drag a module's white line to the left.",
   "QA:The attack is too soft.|In INSTRUMENT mode, switch PICKGUARD off with a double-click. In SYNTH mode, lower the DUAL BAND white line.",
   "QA:The sound pumps in time.|That is SIDEKICK: double-click its name to switch it off.",
  ]),
 ],
 hd=('Name', 'Value', 'Effect'),
 ctl=[
  ('Mode', 'INSTRUMENT, SYNTH', 'Pick the type of bass.'),
  ('LEARN / STOP', 'button', 'Starts and stops the analysis (§ 3).'),
  ('INPUT GAIN', '−36 to +36 dB', 'Set by Learn; then, more or less compression (§ 8).'),
  ('OUTPUT VOLUME', '−24 to +24 dB (def. 0)', 'Output volume; 0 = same perceived volume as the input.'),
  ('LIVE', 'on / off (def. off)', 'Half the compression (§ 8).'),
  ('Module name', 'double-click', 'Switches the module off or on. When off, it is greyed out and shows OFF.'),
  ('White line', '0 to 2× the original', 'Sets the module amount. No line on PICKGUARD, BASS CENTER and SIDEKICK.'),
 ],
 inst=[
  ('1  EXPANDER', '−18 dB (0 to 36)', 'Lowers the background noise between notes. It closes just above the measured noise, so the sustain can ring out.'),
  ('2  PICKGUARD', 'attack −36 %, sustain +16 %', 'Softens the pick attack and supports the note (RM1982Transient).'),
  ('3  OPTO', '2.5 dB (0 to 5)', 'RMEL8 type compressor in 10:1 Opto: holds the level all the time.'),
  ('4  DUAL BAND', '4.5 dB (0 to 9)', 'Below 220 Hz, RM1982comp type RMS compressor. Above, very light tape saturation. One control for both; the bar shows the low band, whose level is made up.'),
  ('5  SIDECHAIN', '4.5 dB (0 to 9)', 'The kick (channels 3/4) lowers the bass below 220 Hz (§ 7).'),
  ('6  CLIP', '2 dB (0 to 4)', 'Soft clipper on the loudest attacks; the held note is hardly touched.'),
 ],
 syn=[
  ('1  BASS CENTER', 'below 80 Hz', 'Makes the low end mono by removing the side signal. The bar shows how much stereo is removed.'),
  ('2  SIDEKICK', '1/2, 1/4 (def.), 1/8', 'Tempo-synced ducking (RMsidekicker, SOFT curve). Off by default.'),
  ('4  DUAL BAND', '4.5 dB (0 to 9)', 'The same compressor below 220 Hz. Above, a transient designer reduces the attack (about 4 dB, 8 at maximum).'),
 ],
)
KB.update({'RMautobassDyn': ("Un clic sur la valeur affichée ouvre aussi la saisie. Ctrl-clic sur INPUT GAIN revient à la valeur trouvée par le Learn. Les traits blancs suivent les mêmes règles : Shift, Ctrl-clic, molette, saisie.",
                             "Clicking the displayed value also opens the entry box. Ctrl-click INPUT GAIN to go back to the value found by Learn. The white lines follow the same rules: Shift, Ctrl-click, wheel, typing.")})
TM.update({'RMautobassDyn': ('', '')})

if __name__ == '__main__':
    for lang in ('FR', 'EN'): print(build(AB, lang))
