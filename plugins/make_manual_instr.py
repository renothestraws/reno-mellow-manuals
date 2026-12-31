# Manuel RMsynth (FR / EN)
# python3 make_manual_instr.py (dans plugins/) ; mise en page et textes communs de make_manual_dyn.py
# Images : façade rendue par le code du plug-in (moteur JSFX ysfx), dans RMsynth/
from make_manual_dyn import install_fr, install_en, KB, TM, build

def cat(l): return [x.replace('<b>Dynamics</b>', '<b>Instruments</b>') for x in l[:2]]

SY = dict(name='RMsynth', img='rmsynth_osc.png', version='2.1')
SY['FR'] = dict(
 sub="Synthétiseur hybride pour REAPER : tables d'onde, samples, arpégiateur et effets",
 cap="La façade de RMsynth, page OSC, avec le preset Reese (rendu par le code du plug-in, couleur verte).",
 S=[
  ('1. Présentation', [
   "<b>RMsynth</b> réunit dans un seul instrument deux oscillateurs à tables d'onde, un sub, un bruit et un lecteur de samples. "
   "Le tout passe dans un filtre, des enveloppes, des LFO et six effets. Débutant ? Choisissez un preset et jouez : 170 sont fournis.",
   "IMAGE",
   "Le haut de la façade change selon la page choisie : <b>OSC, SAMPLE, MATRIX, ARP, FX</b>. "
   "Le filtre, les enveloppes, les LFO et la barre de jeu restent toujours visibles en bas.",
  ]),
  ('2. Installation', cat(install_fr('RMsynth')) + [
   "Le plug-in apparaît dans la liste des effets sous le nom <b>JS: RMsynth</b>. Insérez-le sur une piste, armez-la, choisissez votre clavier "
   "comme entrée MIDI et activez l'écoute (monitoring). Une piste qui contient un item MIDI fonctionne aussi.",
  ]),
  ('3. Premier son', [
   "<b>1.</b> Cliquez sur une catégorie : BASS, LEAD, PAD, ANALOG, PLUCK, KEYS, BELL ou FX. "
   "<b>2.</b> Passez d'un preset à l'autre avec <b>&lt;</b> et <b>&gt;</b>, ou cliquez sur le nom pour ouvrir la liste complète. "
   "<b>3.</b> Tournez CUTOFF : c'est le réglage qui change le plus le son, à condition que le filtre soit sur ON.",
   'TAB:pre',
   "Une étoile après le nom signale un preset modifié. Les emplacements utilisateur sont enregistrés <b>dans le projet</b>. Pour retrouver un son "
   "dans un autre projet, enregistrez-le aussi avec le bouton <b>+</b> (Presets) de la fenêtre d'effet de REAPER.",
  ]),
  ('4. Page OSC : les sources', [
   "<b>OSC A</b> et <b>OSC B</b> sont identiques. Chacun lit une table de 16 formes d'onde ; WT POS se promène de l'une à l'autre.", 'TAB:osc',
   "<b>SUB</b> : une onde simple (SIN, TRI, SAW, SQR, PLS) pour renforcer le grave. OCTAVE va de −3 à +1. "
   "<b>DIRECT</b> l'envoie sans passer par le filtre, ce qui garde le bas du spectre intact.",
   "Depuis la version 2.1, le sub change de note <b>sans clic</b> : son onde n'est plus coupée en plein mouvement et son niveau suit l'enveloppe en douceur (environ 5 ms).",
   "<b>NOISE</b> : un bruit, du plus sombre au plus clair avec COLOR. Utile pour l'attaque d'un lead, le souffle d'un pad ou les effets.",
   "Le bouton <b>FILTER</b> de chaque source décide si elle traverse le filtre.",
  ]),
  ('5. Page SAMPLE : vos propres sons', [
   "IMG:rmsynth_smp.png|La page SAMPLE avec cinq fichiers WAV répartis sur le clavier.",
   "Glissez un ou plusieurs <b>fichiers WAV</b> sur la façade : la page s'ouvre, la couche s'allume et chaque fichier devient une <b>zone</b> (64 au maximum).",
   "BUL:<b>Note de base (ROOT)</b> : lue dans le nom du fichier (<i>Pluck C3</i>, <i>F#4</i>, <i>060</i>), sinon détectée d'après le son. "
   "Un clic sur <b>C4 = 60</b> passe à la convention C3 = 60 : faites-le avant de glisser les fichiers.",
   "BUL:<b>MAP</b> répartit les zones sur le clavier. Deux zones de même note de base deviennent deux couches de vélocité.",
   "BUL:<b>DETECT</b> cherche à nouveau la note de la zone choisie. <b>REMOVE</b> la retire, <b>CLEAR</b> vide tout.",
   "BUL:<b>LOW, HIGH, VEL LO, VEL HI, GAIN, TUNE</b> se glissent à la souris ou se tapent après un double-clic.",
   "BUL:<b>LOOP</b> fait tourner le son entre les marqueurs L et E de la forme d'onde ; LOOP XFADE adoucit le raccord. S est le point de départ. "
   "<b>REVERSE</b> lit à l'envers, sans boucle.",
   "Le projet retient l'<b>emplacement</b> des fichiers, pas leur contenu : ne les déplacez pas. Les presets d'usine ne touchent pas à cette couche.",
  ]),
  ('6. Le filtre', ['TAB:fil']),
  ('7. Enveloppes, LFO et modulation', [
   "<b>ENV 1</b> règle toujours le volume : ATTACK, HOLD, DECAY, SUSTAIN, RELEASE. <b>ENV 2</b> et <b>ENV 3</b> sont libres. "
   "<b>G-ENV</b> se dessine avec huit points.",
   "<b>Pour moduler un potard, tirez l'onglet</b> ENV, LFO ou G-ENV et lâchez-le sur ce potard. La quantité se règle ensuite page MATRIX. "
   "Clic droit sur le potard pour retirer la modulation.",
   "IMG:rmsynth_mat.png|La page MATRIX : huit modulations au maximum. Ici, le LFO 1 ouvre et ferme un peu le filtre.",
   'TAB:mod',
  ]),
  ('8. Page ARP : arpèges et accords', [
   "IMG:rmsynth_arp.png|L'arpégiateur et la mémoire d'accords, allumés ensemble.",
   'TAB:arp',
   "Les deux se cumulent : une seule touche peut jouer un accord, que l'arpégiateur égrène ensuite.",
  ]),
  ('9. Page FX : les effets', [
   "IMG:rmsynth_fx.png|Les six effets.",
   "Le son les traverse dans cet ordre : <b>distorsion, chorus, delay, compresseur, réverbe, EQ</b>. La distorsion a six styles "
   "(TUBE, SOFT, HARD, DIODE, FOLD, CRUSH). Le delay suit le tempo du projet.",
   "En fin de chaîne, un <b>limiteur de sécurité</b> invisible empêche la sortie de dépasser 0 dBFS.",
  ]),
  ('10. La barre de jeu', ['TAB:jeu']),
  ('11. Souris et clavier', None),
  ('12. Questions fréquentes', [
   "QA:Je n'entends rien.|Vérifiez que la piste est armée et en écoute, puis cliquez sur INIT : le son de base doit sortir. Page SAMPLE, il faut au moins une zone qui couvre la note jouée.",
   "QA:CUTOFF ne change rien.|Le filtre est sur OFF, ou la source n'a pas son bouton FILTER allumé.",
   "QA:Mes notes de basse se chevauchent.|Allumez MONO. Ajoutez LEGATO et un peu de GLIDE pour les faire glisser de l'une à l'autre.",
   "QA:J'entends un petit clic à la fin des notes.|Le RELEASE est presque à zéro : montez-le vers 15 ms.",
   "QA:Un sample joue une octave trop haut ou trop bas.|Son nom suit l'autre convention : corrigez ROOT, ou changez C4 = 60 et glissez à nouveau les fichiers.",
   "QA:Une zone est rouge.|Le fichier est introuvable ou n'est pas un WAV.",
  ]),
 ],
 hd=('Nom', 'Valeur', 'Effet'),
 pre=[
  ('SAVE', '8 par catégorie', "Enregistre votre son dans un emplacement utilisateur, avec un nom. Le même menu permet de supprimer."),
  ('INIT', 'bouton', 'Repart d\'un son simple.'),
  ('RND', 'bouton', 'Tire un son au hasard. Vos samples sont conservés.'),
 ],
 osc=[
  ('Table', '10 tables', 'BASIC, PWM, SYNC, HARMO, VOWEL, ORGAN, FM, FOLD, GLASS, SPECTRAL.'),
  ('WT POS', '0 à 100 %', 'Position dans la table : la couleur du son.'),
  ('WARP', '13 modes, ou OFF', 'Déforme l\'onde. Le potard dose l\'effet. FM, AM et RM (OTHER) utilisent l\'autre oscillateur, qui doit être allumé.'),
  ('PHASE, RAND', '0 à 100 %', 'Point de départ de l\'onde, et part de hasard à chaque note. RAND à 0 = attaque toujours identique.'),
  ('LEVEL, PAN', '', 'Volume et position gauche / droite.'),
  ('OCT, SEMI, FINE', '±4, ±12, ±100 cents', 'Accord de l\'oscillateur.'),
  ('UNISON', '1 à 8', 'Nombre de copies de l\'onde. DETUNE les écarte, BLEND dose celles des côtés.'),
 ],
 fil=[
  ('Type', '13 types', 'LP (coupe l\'aigu), HP (coupe le grave), BP (garde une bande), en 12 ou 24 dB ; MG LADDER, NOTCH, PEAK, FORMANT (voyelles), COMB + et −, SCREAM.'),
  ('CUTOFF', '20 Hz à 20 kHz', 'Fréquence de coupure. En FORMANT, elle va de A à U.'),
  ('RES', '0 à 100 %', 'Accentue la fréquence de coupure. En SCREAM, elle va jusqu\'au sifflement.'),
  ('DRIVE', '0 à 100 %', 'Saturation avant le filtre.'),
  ('KEY TRACK', '0 à 100 %', 'La coupure suit la note jouée. À mettre à 100 % avec COMB pour rester juste.'),
 ],
 mod=[
  ('LFO 1, LFO 2', '7 formes', 'BPM cale la vitesse sur le tempo. RISE fait arriver l\'effet progressivement.'),
  ('TRIG / FREE / ENV', 'mode du LFO', 'Repart à chaque note / commun à toutes les notes / un seul cycle par note.'),
  ('G-ENV', 'ONE SHOT, LOOP', 'LOOP avec SYNC suit la position du morceau : idéal pour un gate de trance ou un effet de pompe.'),
  ('Autres sources', 'page MATRIX', 'VELOCITY, NOTE, MOD WHEEL, AFTERTOUCH, RANDOM.'),
  ('AMOUNT', '−100 à +100 %', 'Quantité, positive ou négative. Pour les hauteurs, 100 % = 24 demi-tons.'),
 ],
 arp=[
  ('MODE', '7 modes', 'UP, DOWN, UP/DOWN, DOWN/UP, ORDER (ordre joué), RANDOM, CHORD.'),
  ('RATE, OCTAVES', '8/1 à 1/32, 1 à 4', 'Vitesse, calée sur le tempo, et étendue.'),
  ('GATE, SWING', '5 à 100 %, 0 à 75 %', 'Longueur des notes et balancement.'),
  ('PATTERN', '1 à 16 pas', 'Dessinez le niveau de chaque pas ; 0 = silence. STEPS fixe la longueur.'),
  ('LATCH', 'on / off', 'L\'arpège continue quand on lâche les touches.'),
  ('CHORD', '13 accords, ou CUSTOM', 'Une touche joue l\'accord. CUSTOM utilise NOTE 2 à NOTE 5, en demi-tons.'),
  ('INVERSION, STRUM', '', 'Renversement de l\'accord, et décalage des notes comme sur une guitare (120 ms au maximum).'),
 ],
 jeu=[
  ('VOICES', '1 à 16 (déf. 8)', 'Nombre de notes simultanées. Moins de voix = moins de processeur.'),
  ('MONO, LEGATO', 'on / off', 'Une seule note à la fois. Avec LEGATO, les notes liées ne relancent pas les enveloppes.'),
  ('GLIDE', 'OFF à 2 s', 'Glissement d\'une note à l\'autre : seulement entre notes liées (LEGATO) ou toujours (ALWAYS).'),
  ('BEND', '0 à 24 demi-tons', 'Étendue de la molette de pitch.'),
  ('VELOCITY', '0 à 100 %', 'Influence de la force de frappe sur le volume.'),
  ('UNI WIDTH', '0 à 100 %', 'Largeur stéréo de l\'unisson.'),
  ('MASTER', '−36 à +12 dB', 'Volume de sortie.'),
 ],
)
SY['EN'] = dict(
 sub="Hybrid synthesizer for REAPER: wavetables, samples, arpeggiator and effects",
 cap="The RMsynth panel, OSC page, with the Reese preset (rendered from the plug-in code, green colour).",
 S=[
  ('1. Overview', [
   "<b>RMsynth</b> puts two wavetable oscillators, a sub, a noise source and a sample player in one instrument. "
   "They feed a filter, envelopes, LFOs and six effects. New to synths? Pick a preset and play: 170 are included.",
   "IMAGE",
   "The top of the panel changes with the selected page: <b>OSC, SAMPLE, MATRIX, ARP, FX</b>. "
   "The filter, envelopes, LFOs and performance bar always stay visible at the bottom.",
  ]),
  ('2. Installation', cat(install_en('RMsynth')) + [
   "The plug-in shows up in the FX browser as <b>JS: RMsynth</b>. Insert it on a track, arm the track, choose your keyboard as MIDI input and "
   "turn monitoring on. A track with a MIDI item works too.",
  ]),
  ('3. First sound', [
   "<b>1.</b> Click a category: BASS, LEAD, PAD, ANALOG, PLUCK, KEYS, BELL or FX. "
   "<b>2.</b> Step through the presets with <b>&lt;</b> and <b>&gt;</b>, or click the name to open the full list. "
   "<b>3.</b> Turn CUTOFF: it changes the sound more than any other knob, as long as the filter is ON.",
   'TAB:pre',
   "A star after the name marks an edited preset. User slots are saved <b>in the project</b>. To reuse a sound in another project, also save it "
   "with the <b>+</b> (Presets) button of REAPER's FX window.",
  ]),
  ('4. OSC page: the sources', [
   "<b>OSC A</b> and <b>OSC B</b> are identical. Each one reads a table of 16 waveforms; WT POS moves through them.", 'TAB:osc',
   "<b>SUB</b>: a simple wave (SIN, TRI, SAW, SQR, PLS) that reinforces the low end. OCTAVE goes from −3 to +1. "
   "<b>DIRECT</b> sends it around the filter, which keeps the bottom end intact.",
   "Since version 2.1 the sub changes notes <b>without clicks</b>: its wave is no longer cut mid-cycle and its level follows the envelope smoothly (about 5 ms).",
   "<b>NOISE</b>: a noise source, from dark to bright with COLOR. Useful for the attack of a lead, the air of a pad, or effects.",
   "The <b>FILTER</b> button of each source decides whether it goes through the filter.",
  ]),
  ('5. SAMPLE page: your own sounds', [
   "IMG:rmsynth_smp.png|The SAMPLE page with five WAV files mapped across the keyboard.",
   "Drop one or more <b>WAV files</b> on the panel: the page opens, the layer turns on and each file becomes a <b>zone</b> (64 at most).",
   "BUL:<b>Root key (ROOT)</b>: read from the file name (<i>Pluck C3</i>, <i>F#4</i>, <i>060</i>), otherwise detected from the sound. "
   "Clicking <b>C4 = 60</b> switches to the C3 = 60 convention: do it before dropping the files.",
   "BUL:<b>MAP</b> spreads the zones across the keyboard. Two zones with the same root become two velocity layers.",
   "BUL:<b>DETECT</b> looks for the root of the selected zone again. <b>REMOVE</b> deletes it, <b>CLEAR</b> empties everything.",
   "BUL:Drag <b>LOW, HIGH, VEL LO, VEL HI, GAIN, TUNE</b> with the mouse, or double-click to type.",
   "BUL:<b>LOOP</b> repeats the sound between the L and E markers of the waveform; LOOP XFADE smooths the join. S is the start point. "
   "<b>REVERSE</b> plays backwards, without looping.",
   "The project remembers <b>where</b> the files are, not their content: do not move them. Factory presets leave this layer alone.",
  ]),
  ('6. The filter', ['TAB:fil']),
  ('7. Envelopes, LFOs and modulation', [
   "<b>ENV 1</b> always controls the volume: ATTACK, HOLD, DECAY, SUSTAIN, RELEASE. <b>ENV 2</b> and <b>ENV 3</b> are free. "
   "<b>G-ENV</b> is drawn with eight points.",
   "<b>To modulate a knob, drag the</b> ENV, LFO or G-ENV <b>tab</b> and drop it on that knob. Then set the amount on the MATRIX page. "
   "Right-click the knob to remove the modulation.",
   "IMG:rmsynth_mat.png|The MATRIX page: up to eight modulations. Here LFO 1 gently opens and closes the filter.",
   'TAB:mod',
  ]),
  ('8. ARP page: arpeggios and chords', [
   "IMG:rmsynth_arp.png|The arpeggiator and the chord memory, both on.",
   'TAB:arp',
   "They work together: a single key can play a chord, which the arpeggiator then breaks up.",
  ]),
  ('9. FX page: the effects', [
   "IMG:rmsynth_fx.png|The six effects.",
   "The sound goes through them in this order: <b>distortion, chorus, delay, compressor, reverb, EQ</b>. The distortion has six styles "
   "(TUBE, SOFT, HARD, DIODE, FOLD, CRUSH). The delay follows the project tempo.",
   "At the end of the chain, an invisible <b>safety limiter</b> keeps the output from going over 0 dBFS.",
  ]),
  ('10. The performance bar', ['TAB:jeu']),
  ('11. Mouse and keyboard', None),
  ('12. FAQ', [
   "QA:I hear nothing.|Check that the track is armed and monitored, then click INIT: the basic sound should come out. On the SAMPLE page, at least one zone must cover the note you play.",
   "QA:CUTOFF does nothing.|The filter is OFF, or the FILTER button of the source is not lit.",
   "QA:My bass notes overlap.|Turn MONO on. Add LEGATO and a little GLIDE to slide from one note to the next.",
   "QA:I hear a small click at the end of the notes.|RELEASE is almost at zero: raise it to about 15 ms.",
   "QA:A sample plays an octave too high or too low.|Its name uses the other convention: correct ROOT, or switch C4 = 60 and drop the files again.",
   "QA:A zone is red.|The file cannot be found or is not a WAV file.",
  ]),
 ],
 hd=('Name', 'Value', 'Effect'),
 pre=[
  ('SAVE', '8 per category', 'Saves your sound to a named user slot. The same menu lets you delete one.'),
  ('INIT', 'button', 'Starts again from a simple sound.'),
  ('RND', 'button', 'Makes a random sound. Your samples are kept.'),
 ],
 osc=[
  ('Table', '10 tables', 'BASIC, PWM, SYNC, HARMO, VOWEL, ORGAN, FM, FOLD, GLASS, SPECTRAL.'),
  ('WT POS', '0 to 100 %', 'Position in the table: the colour of the sound.'),
  ('WARP', '13 modes, or OFF', 'Bends the wave. The knob sets the amount. FM, AM and RM (OTHER) use the other oscillator, which must be on.'),
  ('PHASE, RAND', '0 to 100 %', 'Start point of the wave, and random part on each note. RAND at 0 = the attack is always the same.'),
  ('LEVEL, PAN', '', 'Volume and left / right position.'),
  ('OCT, SEMI, FINE', '±4, ±12, ±100 cents', 'Oscillator tuning.'),
  ('UNISON', '1 to 8', 'Number of copies of the wave. DETUNE spreads them, BLEND sets the level of the outer ones.'),
 ],
 fil=[
  ('Type', '13 types', 'LP (cuts highs), HP (cuts lows), BP (keeps a band), 12 or 24 dB; MG LADDER, NOTCH, PEAK, FORMANT (vowels), COMB + and −, SCREAM.'),
  ('CUTOFF', '20 Hz to 20 kHz', 'Cutoff frequency. In FORMANT it goes from A to U.'),
  ('RES', '0 to 100 %', 'Emphasizes the cutoff frequency. In SCREAM it goes all the way to whistling.'),
  ('DRIVE', '0 to 100 %', 'Saturation before the filter.'),
  ('KEY TRACK', '0 to 100 %', 'The cutoff follows the note. Set it to 100 % with COMB to stay in tune.'),
 ],
 mod=[
  ('LFO 1, LFO 2', '7 shapes', 'BPM locks the speed to the tempo. RISE brings the effect in gradually.'),
  ('TRIG / FREE / ENV', 'LFO mode', 'Restarts on each note / shared by all notes / one cycle per note.'),
  ('G-ENV', 'ONE SHOT, LOOP', 'LOOP with SYNC follows the song position: ideal for a trance gate or a pumping effect.'),
  ('Other sources', 'MATRIX page', 'VELOCITY, NOTE, MOD WHEEL, AFTERTOUCH, RANDOM.'),
  ('AMOUNT', '−100 to +100 %', 'Positive or negative amount. For pitch, 100 % = 24 semitones.'),
 ],
 arp=[
  ('MODE', '7 modes', 'UP, DOWN, UP/DOWN, DOWN/UP, ORDER (as played), RANDOM, CHORD.'),
  ('RATE, OCTAVES', '8/1 to 1/32, 1 to 4', 'Tempo-locked speed, and range.'),
  ('GATE, SWING', '5 to 100 %, 0 to 75 %', 'Note length and swing.'),
  ('PATTERN', '1 to 16 steps', 'Draw the level of each step; 0 = rest. STEPS sets the length.'),
  ('LATCH', 'on / off', 'The arpeggio keeps going when you release the keys.'),
  ('CHORD', '13 chords, or CUSTOM', 'One key plays the chord. CUSTOM uses NOTE 2 to NOTE 5, in semitones.'),
  ('INVERSION, STRUM', '', 'Chord inversion, and a delay between notes as on a guitar (120 ms at most).'),
 ],
 jeu=[
  ('VOICES', '1 to 16 (def. 8)', 'Number of notes at once. Fewer voices = less CPU.'),
  ('MONO, LEGATO', 'on / off', 'One note at a time. With LEGATO, tied notes do not restart the envelopes.'),
  ('GLIDE', 'OFF to 2 s', 'Slide from one note to the next: only between tied notes (LEGATO) or always (ALWAYS).'),
  ('BEND', '0 to 24 semitones', 'Pitch wheel range.'),
  ('VELOCITY', '0 to 100 %', 'How much playing strength affects the volume.'),
  ('UNI WIDTH', '0 to 100 %', 'Stereo width of the unison.'),
  ('MASTER', '−36 to +12 dB', 'Output volume.'),
 ],
)
KB.update({'RMsynth': ("Un clic sur la valeur affichée ouvre aussi la saisie. Clic droit sur un potard : remettre la valeur par défaut ou retirer une modulation.",
                       "Clicking the displayed value also opens the entry box. Right-click a knob: reset it or remove a modulation.")})
TM.update({'RMsynth': ('', '')})

if __name__ == '__main__':
    for lang in ('FR', 'EN'): print(build(SY, lang))
