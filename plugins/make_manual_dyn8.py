# Manuel RMautodrumDyn (FR / EN)
# python3 make_manual_dyn8.py (dans plugins/) ; mise en page et textes communs de make_manual_dyn.py
from make_manual_dyn import install_fr, install_en, KB, TM, build

AD = dict(name='RMautodrumDyn', img='rmautodrumdyn_kick.png', version='1.0')
AD['FR'] = dict(
 sub="Dynamique de batterie automatique : une écoute, six étages réglés tout seuls",
 cap="La façade de RMautodrumDyn en mode KICK (rendu par le code du plug-in, couleur verte, après un Learn, sur un coup fort).",
 S=[
  ('1. Présentation', [
   "<b>RMautodrumDyn</b> traite la dynamique d'une piste de batterie sans qu'on ait à chercher un seuil. On choisit l'élément, on clique "
   "sur <b>LEARN</b>, on laisse jouer, on clique sur <b>STOP</b> : le plug-in distingue les vrais coups de la repisse, puis règle six étages "
   "à la suite (transitoires, gate, débleeder, compression, écrêtage…).",
   "IMAGE",
   "Six modes : <b>KICK</b>, <b>SNARE</b>, <b>TOMS</b>, <b>OH</b> (overheads), <b>HH</b> (charley) et <b>CYMBAL</b> (micro de cymbale). "
   "La façade est un rack 19 pouces, pensé pour le docker du bas de REAPER. <b>Latence nulle</b> : utilisable au mixage comme sur scène.",
  ]),
  ('2. Installation', install_fr('RMautodrumDyn')),
  ('3. Le Learn, pas à pas', [
   "<b>1.</b> Insérez une instance par piste et choisissez son mode en haut de la façade. Tant qu'aucun Learn n'est fait, rien n'est traité et LEARN clignote. "
   "<b>2.</b> Cliquez sur <b>LEARN</b>, puis lancez la lecture ou faites jouer le batteur. "
   "<b>3.</b> Cliquez sur <b>STOP</b> après <b>15 secondes au moins</b>. Le calcul prend en général quelques secondes.",
   "BUL:Donnez-lui <b>un passage représentatif et fort</b> : des coups forts, des coups faibles, et le reste de la batterie qui joue. C'est ainsi qu'il mesure la repisse.",
   "BUL:<b>L'élément doit vraiment jouer pendant le Learn.</b> Sur une piste de tom, lancez-le sur un passage avec des roulements. Sans tom, il "
   "prendrait la caisse claire pour un tom.",
   "BUL:Il faut 8 coups en KICK et SNARE, 4 en TOMS. Sinon le Learn est refusé (<b>NOT ENOUGH HITS</b>), comme un Learn trop court "
   "(<b>TOO SHORT</b>), et l'ancien réglage est conservé.",
   "BUL:Durée utile : 10 minutes en KICK, environ 2 min 30 dans les autres modes (à 48 kHz).",
   "BUL:<b>Refaire un Learn ne coupe pas le traitement</b> : les réglages en place continuent de travailler pendant l'analyse, puis glissent "
   "vers les nouveaux en une demi-seconde. On peut donc réapprendre en plein concert, d'un morceau à l'autre.",
   "BUL:Chaque mode garde son propre Learn et ses propres réglages. Tout est enregistré avec le projet.",
  ]),
  ('4. Réglages', ['TAB:ctl',
   "<b>Le trait blanc est un fader</b> : tirez-le de 0 (rien) jusqu'au double de la valeur d'origine. Les autres étages gardent leur propre cible, "
   "inutile de refaire un Learn. Ces commandes demandent un Learn (sinon : <b>LEARN FIRST</b>).",
  ]),
  ('5. Modes KICK, SNARE et TOMS', [
   "<b>KICK</b>", 'TAB:kick',
   "<b>SNARE</b> : les ghost notes passent avant tout. Le Learn place les portes sous la plus faible des vraies frappes.", 'TAB:snare',
   "<b>TOMS</b> : une instance par piste de tom. Le gate se ferme complètement, et il n'écoute que quand le débleeder a reconnu un tom.", 'TAB:toms',
   "Un tom joué très faiblement peut rester muet si la repisse est aussi forte que lui. Tirez alors le trait blanc du GATE vers la gauche : "
   "la porte ne baissera plus que de la valeur affichée.",
  ]),
  ('6. Mode OH (overheads stéréo)', [
   "IMG:rmautodrumdyn_oh.png|Le mode OH après un Learn : le côté droit est plus fort de 3,1 dB, LEVEL le corrige.",
   'TAB:oh',
  ]),
  ('7. Modes HH et CYMBAL', [
   "IMG:rmautodrumdyn_hh.png|Le mode HH après un Learn, sur un crash.",
   "Le même principe que OH, pour un micro de charley ou de cymbale :", 'TAB:hh',
   "<b>CYMBAL</b> est identique, avec un débleeder qui n'agit que sous 400 Hz. Faites le Learn sur un passage qui contient les crashs les plus "
   "forts et de la caisse claire : le seuil se place juste au-dessus de la repisse.",
  ]),
  ('8. Les niveaux et le mode LIVE', [
   "<b>Sortie</b> : la crête la plus forte du Learn ressort <b>au même niveau crête qu'à l'entrée</b>. Le corps du son peut donc paraître plus fort. "
   "Le premier Learn met OUTPUT VOLUME à 0 dB, les suivants gardent votre correction.",
   "<b>INPUT GAIN</b> est placé par le Learn. Ensuite, il devient un potard « plus ou moins de compression » : le volume perçu reste à peu près "
   "stable et les seuils des portes ne bougent pas. Ctrl-clic revient à la valeur du Learn.",
   "<b>LIVE</b> divise par deux la compression (en dB), sans refaire de Learn : COMP et VCA en KICK, COMP ou VCA et UPWARD en SNARE et TOMS, DUCK, "
   "GLUE ou OPTO et HARSH dans les autres modes. Les portes et le clipper restent entiers.",
   "Un écrêteur de sécurité à 0 dBFS, invisible et toujours actif, termine la chaîne.",
  ]),
  ('9. Souris et clavier', None),
  ('10. Questions fréquentes', [
   "QA:La caisse claire ouvre encore la porte d'un tom.|Refaites un Learn sur un passage qui contient à la fois des toms et de la caisse claire forte. "
   "Vérifiez aussi que le tom joue bien pendant l'analyse.",
   "QA:Je veux moins de compression.|Allumez LIVE, baissez INPUT GAIN de quelques dB, ou tirez vers la gauche le trait blanc d'un étage.",
   "QA:Un étage ne me plaît pas.|Double-cliquez sur son nom : il est coupé, et les autres continuent de travailler.",
   "QA:Puis-je l'utiliser sur un bus de toms ?|Il est conçu pour une piste par tom : le Learn apprend le timbre d'un seul fût.",
  ]),
 ],
 hd=('Nom', 'Valeur', 'Effet'),
 ctl=[
  ('KICK … CYMBAL', 'boutons', 'Choisit l\'élément traité.'),
  ('LEARN / STOP', 'bouton', 'Lance et arrête l\'analyse (§ 3).'),
  ('INPUT GAIN', '−36 à +36 dB', 'Placé par le Learn ; ensuite, plus ou moins de compression (§ 8).'),
  ('OUTPUT VOLUME', '−24 à +24 dB (déf. 0)', 'Volume de sortie ; 0 = même crête qu\'à l\'entrée.'),
  ('LIVE', 'on / off (déf. off)', 'Compression divisée par deux (§ 8).'),
  ('Nom d\'un étage', 'double-clic', 'Coupe ou remet l\'étage. Coupé, il est grisé et affiche OFF.'),
  ('Trait blanc', '0 à 2× l\'origine', 'Dose l\'étage. Pas de trait sur TRANS et DEBLEED.'),
 ],
 kick=[
  ('1  TRANS', 'attack +20 %', 'Renforce l\'attaque (RM1982Transient).'),
  ('2  GATE', '−9 dB (0 à 18)', 'Baisse ce qui n\'est pas un coup. Seuil appris.'),
  ('3  DEBLEED', 'au-dessus de 200 Hz', 'Retire la repisse aiguë entre les coups (RM1982debleed).'),
  ('4  COMP', '4,5 dB (0 à 9)', 'Compresseur type RM9000JDYN, 4:1.'),
  ('5  VCA', '2 dB (0 à 4)', 'Compresseur type RM160A, OverEasy, 4:1.'),
  ('6  CLIP', '2 dB (0 à 4)', 'Hard clipper sur les coups les plus forts.'),
 ],
 snare=[
  ('1  TRANS', 'attack +15 %, sustain −15 %', 'Plus d\'attaque, un peu moins de résonance.'),
  ('2  DEBLEED', 'au-dessus de 1,5 kHz', 'Retire charley et cymbales entre les coups. Seuil appris.'),
  ('3  GATE', '−18 dB (0 à 36)', 'Expandeur 2:1. Seuil appris, sous les ghost notes.'),
  ('4  COMP', '6 dB (0 à 12)', 'Compresseur type RMEL8.'),
  ('5  UPWARD', '+1,5 dB (0 à 3)', 'Remonte les coups faibles qui ouvrent le gate, jamais les forts.'),
  ('6  CLIP', '3 dB (0 à 6)', 'Hard clipper sur les coups les plus forts.'),
 ],
 toms=[
  ('1  TRANS', 'attack +20 %, sustain −10 %', 'Attaque courte et nette.'),
  ('2  DEBLEED', '−24 dB au-dessus de 405 Hz', 'Retire la repisse aiguë. Seuil appris d\'après le grave du tom.'),
  ('3  GATE', '−100 dB (0 à 100)', 'Silence entre les coups. Seuil appris.'),
  ('4  VCA', '3 dB (0 à 6)', 'Compresseur type RM160A, hard knee, 4:1.'),
  ('5  UPWARD', '+1,5 dB (0 à 3)', 'Remonte les coups faibles, jamais les forts.'),
  ('6  CLIP', '3 dB (0 à 6)', 'Hard clipper sur les coups les plus forts.'),
 ],
 oh=[
  ('1  LEVEL', '3 dB au plus (0 à 6)', 'Équilibre gauche / droite. L\'écart est mesuré par le Learn et corrigé de façon fixe : l\'image ne bouge pas pendant le morceau.'),
  ('2  TRANS', 'sustain −60 %', 'Réduit la résonance dans le grave, surtout sous 400 Hz : moins de pièce et de fûts.'),
  ('3  DUCK', '3 dB (0 à 6)', 'Compresseur très rapide qui écoute 100–300 Hz : recule l\'attaque des fûts, pas les cymbales.'),
  ('4  GLUE', '2 dB (0 à 4)', 'Type RMGbuss, 2:1, attack 10 ms, auto-release : lie l\'ensemble.'),
  ('5  HARSH', '3 dB (0 à 6)', 'Compresse seulement la zone 2–6 kHz, sur le niveau moyen (RMS) : adoucit les cymbales, ignore la caisse claire.'),
  ('6  CLIP', '0,5 dB (0 à 1)', 'Soft clipper, jamais plus de 1 dB.'),
 ],
 hh=[
  ('1  DEBLEED', '−18 dB sous 600 Hz', 'Le grave reste baissé et ne s\'ouvre que sur les sons aigus les plus forts. Seuil appris.'),
  ('2  TRANS', 'sustain −60 %', 'Réduit la résonance sous 800 Hz.'),
  ('3  DUCK', '3 dB (0 à 6)', 'Recule l\'attaque des fûts. Se tait quand un crash domine.'),
  ('4  OPTO', '2 dB (0 à 4)', 'Compresseur type RM3A, en Limit.'),
  ('5  HARSH', '3 dB (0 à 6)', 'Compresse la zone 2–6 kHz, sur le niveau moyen.'),
  ('6  CLIP', '0,5 dB (0 à 1)', 'Soft clipper, jamais plus de 1 dB.'),
 ],
)
AD['EN'] = dict(
 sub="Automatic drum dynamics: listen once, six stages set themselves",
 cap="The RMautodrumDyn panel in KICK mode (rendered from the plug-in code, green colour, after a Learn, on a loud hit).",
 S=[
  ('1. Overview', [
   "<b>RMautodrumDyn</b> handles the dynamics of a drum track without a single threshold to find. Pick the drum, click <b>LEARN</b>, let it "
   "play, click <b>STOP</b>: the plug-in tells real hits from bleed, then sets six stages in a row (transients, gate, debleeder, compression, "
   "clipping…).",
   "IMAGE",
   "Six modes: <b>KICK</b>, <b>SNARE</b>, <b>TOMS</b>, <b>OH</b> (overheads), <b>HH</b> (hi-hat) and <b>CYMBAL</b> (cymbal mic). "
   "The panel is a 19-inch rack made for REAPER's bottom docker. <b>Zero latency</b>: it works for mixing and on stage.",
  ]),
  ('2. Installation', install_en('RMautodrumDyn')),
  ('3. Learn, step by step', [
   "<b>1.</b> Insert one instance per track and pick its mode at the top of the panel. Until a Learn is done nothing is processed, and LEARN blinks. "
   "<b>2.</b> Click <b>LEARN</b>, then start playback or have the drummer play. "
   "<b>3.</b> Click <b>STOP</b> after <b>at least 15 seconds</b>. The calculation usually takes a few seconds.",
   "BUL:Give it <b>a typical, loud part</b>: loud hits, soft hits, and the rest of the kit playing. That is how it measures the bleed.",
   "BUL:<b>The drum must actually play during Learn.</b> On a tom track, run it on a part with fills. With no tom, it would take the snare for a tom.",
   "BUL:It needs 8 hits in KICK and SNARE, 4 in TOMS. Otherwise Learn is refused (<b>NOT ENOUGH HITS</b>), as is a Learn that is too short "
   "(<b>TOO SHORT</b>), and the previous settings are kept.",
   "BUL:Useful length: 10 minutes in KICK, about 2 min 30 in the other modes (at 48 kHz).",
   "BUL:<b>Learning again does not interrupt the processing</b>: the current settings keep working during the analysis, then glide to the new "
   "ones in half a second. You can re-learn in the middle of a show, from one song to the next.",
   "BUL:Each mode keeps its own Learn and its own settings. Everything is saved with the project.",
  ]),
  ('4. Controls', ['TAB:ctl',
   "<b>The white line is a fader</b>: drag it from 0 (nothing) up to twice the original amount. The other stages keep their own target, "
   "no need to run Learn again. These controls need a Learn (otherwise: <b>LEARN FIRST</b>).",
  ]),
  ('5. KICK, SNARE and TOMS modes', [
   "<b>KICK</b>", 'TAB:kick',
   "<b>SNARE</b>: ghost notes come first. Learn sets the gates below the softest real hit.", 'TAB:snare',
   "<b>TOMS</b>: one instance per tom track. The gate closes completely, and it only listens once the debleeder has recognised a tom.", 'TAB:toms',
   "A very soft tom hit can stay silent when the bleed is as loud as it is. In that case drag the GATE white line to the left: the gate then only "
   "goes down by the amount shown.",
  ]),
  ('6. OH mode (stereo overheads)', [
   "IMG:rmautodrumdyn_oh.png|OH mode after a Learn: the right side is 3.1 dB louder, LEVEL corrects it.",
   'TAB:oh',
  ]),
  ('7. HH and CYMBAL modes', [
   "IMG:rmautodrumdyn_hh.png|HH mode after a Learn, on a crash.",
   "The same idea as OH, for a hi-hat or cymbal mic:", 'TAB:hh',
   "<b>CYMBAL</b> is identical, with a debleeder that only works below 400 Hz. Run Learn on a part with the loudest crashes and some snare: "
   "the threshold is set just above the bleed.",
  ]),
  ('8. Levels and LIVE mode', [
   "<b>Output</b>: the loudest peak of the Learn comes out <b>at the same peak level as it went in</b>, so the body of the sound can seem louder. "
   "The first Learn puts OUTPUT VOLUME at 0 dB, the next ones keep your correction.",
   "<b>INPUT GAIN</b> is set by Learn. After that it becomes a « more or less compression » knob: the perceived volume stays about the same and "
   "the gate thresholds do not move. Ctrl-click goes back to the learned value.",
   "<b>LIVE</b> halves the compression (in dB), with no new Learn: COMP and VCA in KICK, COMP or VCA and UPWARD in SNARE and TOMS, DUCK, GLUE or "
   "OPTO and HARSH in the other modes. The gates and the clipper stay full.",
   "An invisible, always-on safety clipper at 0 dBFS ends the chain.",
  ]),
  ('9. Mouse and keyboard', None),
  ('10. FAQ', [
   "QA:The snare still opens the gate of a tom.|Run Learn again on a part with both toms and loud snare. Also check that the tom really plays "
   "during the analysis.",
   "QA:I want less compression.|Turn LIVE on, turn INPUT GAIN down a few dB, or drag a stage's white line to the left.",
   "QA:I do not like one of the stages.|Double-click its name: it is switched off, and the others keep working.",
   "QA:Can I use it on a tom bus?|It is made for one track per tom: Learn studies the tone of a single drum.",
  ]),
 ],
 hd=('Name', 'Value', 'Effect'),
 ctl=[
  ('KICK … CYMBAL', 'buttons', 'Pick the drum to process.'),
  ('LEARN / STOP', 'button', 'Starts and stops the analysis (§ 3).'),
  ('INPUT GAIN', '−36 to +36 dB', 'Set by Learn; then, more or less compression (§ 8).'),
  ('OUTPUT VOLUME', '−24 to +24 dB (def. 0)', 'Output volume; 0 = same peak as the input.'),
  ('LIVE', 'on / off (def. off)', 'Half the compression (§ 8).'),
  ('Stage name', 'double-click', 'Switches the stage off or on. When off, it is greyed out and shows OFF.'),
  ('White line', '0 to 2× the original', 'Sets the stage amount. No line on TRANS and DEBLEED.'),
 ],
 kick=[
  ('1  TRANS', 'attack +20 %', 'Strengthens the attack (RM1982Transient).'),
  ('2  GATE', '−9 dB (0 to 18)', 'Lowers what is not a hit. Learned threshold.'),
  ('3  DEBLEED', 'above 200 Hz', 'Removes high-frequency bleed between hits (RM1982debleed).'),
  ('4  COMP', '4.5 dB (0 to 9)', 'RM9000JDYN type compressor, 4:1.'),
  ('5  VCA', '2 dB (0 to 4)', 'RM160A type compressor, OverEasy, 4:1.'),
  ('6  CLIP', '2 dB (0 to 4)', 'Hard clipper on the loudest hits.'),
 ],
 snare=[
  ('1  TRANS', 'attack +15 %, sustain −15 %', 'More attack, a little less ring.'),
  ('2  DEBLEED', 'above 1.5 kHz', 'Removes hi-hat and cymbals between hits. Learned threshold.'),
  ('3  GATE', '−18 dB (0 to 36)', '2:1 expander. Learned threshold, below the ghost notes.'),
  ('4  COMP', '6 dB (0 to 12)', 'RMEL8 type compressor.'),
  ('5  UPWARD', '+1.5 dB (0 to 3)', 'Lifts soft hits that open the gate, never the loud ones.'),
  ('6  CLIP', '3 dB (0 to 6)', 'Hard clipper on the loudest hits.'),
 ],
 toms=[
  ('1  TRANS', 'attack +20 %, sustain −10 %', 'Short, clean attack.'),
  ('2  DEBLEED', '−24 dB above 405 Hz', 'Removes high-frequency bleed. Threshold learned from the low end of the tom.'),
  ('3  GATE', '−100 dB (0 to 100)', 'Silence between hits. Learned threshold.'),
  ('4  VCA', '3 dB (0 to 6)', 'RM160A type compressor, hard knee, 4:1.'),
  ('5  UPWARD', '+1.5 dB (0 to 3)', 'Lifts soft hits, never the loud ones.'),
  ('6  CLIP', '3 dB (0 to 6)', 'Hard clipper on the loudest hits.'),
 ],
 oh=[
  ('1  LEVEL', '3 dB at most (0 to 6)', 'Left / right balance. Learn measures the difference and the correction is fixed: the image does not move during the song.'),
  ('2  TRANS', 'sustain −60 %', 'Reduces the ring in the low end, mostly below 400 Hz: less room and drum boom.'),
  ('3  DUCK', '3 dB (0 to 6)', 'Very fast compressor listening to 100–300 Hz: pushes back the drum attacks, not the cymbals.'),
  ('4  GLUE', '2 dB (0 to 4)', 'RMGbuss type, 2:1, 10 ms attack, auto-release: holds the kit together.'),
  ('5  HARSH', '3 dB (0 to 6)', 'Compresses only 2–6 kHz, on the average (RMS) level: softens cymbals, ignores the snare.'),
  ('6  CLIP', '0.5 dB (0 to 1)', 'Soft clipper, never more than 1 dB.'),
 ],
 hh=[
  ('1  DEBLEED', '−18 dB below 600 Hz', 'The low end stays down and only opens on the loudest high-pitched sounds. Learned threshold.'),
  ('2  TRANS', 'sustain −60 %', 'Reduces the ring below 800 Hz.'),
  ('3  DUCK', '3 dB (0 to 6)', 'Pushes back the drum attacks. Stays quiet when a crash dominates.'),
  ('4  OPTO', '2 dB (0 to 4)', 'RM3A type compressor, in Limit.'),
  ('5  HARSH', '3 dB (0 to 6)', 'Compresses 2–6 kHz, on the average level.'),
  ('6  CLIP', '0.5 dB (0 to 1)', 'Soft clipper, never more than 1 dB.'),
 ],
)
KB.update({'RMautodrumDyn': ("Un clic sur la valeur affichée ouvre aussi la saisie. Ctrl-clic sur INPUT GAIN revient à la valeur trouvée par le Learn. Les traits blancs suivent les mêmes règles : Shift, Ctrl-clic, molette, saisie.",
                             "Clicking the displayed value also opens the entry box. Ctrl-click INPUT GAIN to go back to the value found by Learn. The white lines follow the same rules: Shift, Ctrl-click, wheel, typing.")})
TM.update({'RMautodrumDyn': ('', '')})

if __name__ == '__main__':
    for lang in ('FR', 'EN'): print(build(AD, lang))
