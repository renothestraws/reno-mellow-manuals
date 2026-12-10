# Manuels RM1982Gain, RM1982Meter, RM1982Trig, RM1982gen, RM1982width, RMautomix, RMstereoencode, RMtimeadjust (FR / EN)
# python3 make_manual_util.py (dans plugins/) ; mise en page et textes communs de make_manual_dyn.py
from make_manual_dyn import KB, TM, build
from make_manual_dyn3 import NOPRE_FR, NOPRE_EN
from make_manual_eqcol1 import inst, meters_fr, meters_en, ALL, ALL_EN

# ================================================================ RM1982Gain
GN = dict(name='RM1982Gain', img='rm1982gain_face.png', version='1.10')
GN['FR'] = dict(
 sub="Étage de gain transparent avec vumètres de calibration",
 cap="La façade de RM1982Gain (rendu par le code du plug-in, couleur verte, réglages par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RM1982Gain</b> est l'outil du <b>gain staging</b> : un gain parfaitement transparent et deux vumètres calibrés. Placé en premier sur "
   "chaque piste, il amène le signal vers 0 VU (−18 dBFS RMS), le niveau pour lequel les clones analogiques ReNo Mellow sont calibrés.",
   "IMAGE",
   "Aucune coloration, aucun écrêtage : le signal peut dépasser 0 dBFS (virgule flottante) ; le voyant <b>CLIP</b> signale seulement un "
   "passage au-dessus de 0 dBFS au point de mesure. Le gain est lissé pour éviter les clics. Latence nulle.",
  ]),
  ('2. Installation', inst('FR', 'RM1982Gain', 'Utility', NOPRE_FR)),
  ('3. Gain, calibration et mesures', [x for x in meters_fr('RM1982Gain') if 'DRIVE' not in x and 'HQ' not in x and 'écrêteur' not in x and 'CALIB' not in x] + [
   "BUL:<b>GAIN</b> (−24 à +24 dB) : volume, sans aucune couleur.",
   "BUL:<b>CALIB</b> (−28 à −6 dBFS RMS) : niveau qui donne 0 VU (défaut −18 dBFS = +4 dBu, la calibration des clones ReNo Mellow)."]),
  ('4. Souris et clavier', None),
  ('5. Bien démarrer', [
   "<b>1.</b> METER sur <b>IN</b> : regardez le niveau qui arrive. <b>2.</b> METER sur <b>OUT</b> et réglez <b>GAIN</b> pour que l'aiguille "
   "tourne autour de 0 VU sur les passages normaux, avec quelques excursions vers +3. <b>3.</b> Les plug-ins suivants travaillent alors au "
   "niveau prévu.",
  ]),
 ],
)
GN['EN'] = dict(
 sub="Transparent gain stage with calibration VU meters",
 cap="The RM1982Gain panel (rendered from the plug-in code, green colour, default settings, no signal).",
 S=[
  ('1. Overview', [
   "<b>RM1982Gain</b> is the <b>gain staging</b> tool: a perfectly transparent gain and two calibrated VU meters. Placed first on each track, "
   "it brings the signal to 0 VU (−18 dBFS RMS), the level ReNo Mellow analogue clones are calibrated for.",
   "IMAGE",
   "No colour, no clipping: the signal can go above 0 dBFS (floating point); the <b>CLIP</b> light only signals a pass above 0 dBFS at the "
   "metering point. The gain is smoothed to avoid clicks. Zero latency.",
  ]),
  ('2. Installation', inst('EN', 'RM1982Gain', 'Utility', NOPRE_EN)),
  ('3. Gain, calibration and metering', [x for x in meters_en('RM1982Gain') if 'DRIVE' not in x and 'HQ' not in x and 'clipper' not in x and 'CALIB' not in x] + [
   "BUL:<b>GAIN</b> (−24 to +24 dB): volume, with no colour at all.",
   "BUL:<b>CALIB</b> (−28 to −6 dBFS RMS): level that reads 0 VU (default −18 dBFS = +4 dBu, the ReNo Mellow clones' calibration)."]),
  ('4. Mouse and keyboard', None),
  ('5. Getting started', [
   "<b>1.</b> METER on <b>IN</b>: look at the incoming level. <b>2.</b> METER on <b>OUT</b> and set <b>GAIN</b> so the needle sits around "
   "0 VU on normal passages, with a few swings towards +3. <b>3.</b> The following plug-ins then work at the intended level.",
  ]),
 ],
)

# ================================================================ RM1982Meter
MT = dict(name='RM1982Meter', img='rm1982meter_face.png', version='1.8')
MT['FR'] = dict(
 sub="Mètre crête / RMS / plage dynamique",
 cap="La façade de RM1982Meter (rendu par le code du plug-in, couleur verte, réglages par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RM1982Meter</b> affiche d'un coup d'œil la crête, le RMS, la <b>plage dynamique</b> et la corrélation stéréo, dans l'esprit du TT "
   "Dynamic Range Meter. Utile sur le master pour voir si un mix est trop compressé, ou sur une piste pour vérifier ses niveaux.",
   "IMAGE",
   "BUL:<b>PEAK</b> (barre fine) : crête échantillon par canal, retombée 20 dB / 1,7 s, valeur maximale dans la case à droite.",
   "BUL:<b>RMS</b> (barre large) : RMS glissant sur 300 ms par canal.",
   "BUL:<b>DYN. RANGE</b> : crête maximale des 3 dernières secondes moins le RMS des 3 dernières secondes (barre centrale). Plus le chiffre "
   "est bas, plus le son est compressé.",
   "BUL:<b>CORRELATION</b> : de −1 (opposition de phase) à +1 (mono).",
   "L'audio n'est pas modifié (sauf avec MONO). Latence nulle.",
  ]),
  ('2. Installation', inst('FR', 'RM1982Meter', 'Utility', NOPRE_FR)),
  ('3. Réglages', ['TABLE']),
  ('4. Souris et clavier', None),
  ('5. Repères', [
   "BUL:<b>DR 14 dB et plus</b> (vert) : dynamique naturelle (acoustique, jazz, classique).",
   "BUL:<b>DR 9 à 14 dB</b> : pop et rock bien mixés.",
   "BUL:<b>DR sous 6 dB</b> (rouge) : très compressé ; les attaques souffrent.",
   "Ces seuils se règlent dans COLOR THRESHOLDS selon vos goûts et le style.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('COLOR THRESHOLDS', '3 seuils par mesure', 'Passage au jaune, à l\'orange, au rouge. Défauts : PEAK −12 / −6 / −3 dBFS, RMS −18 / −12 / −9 dBFS, DR 14 / 9 / 6 dB (pour le DR, plus bas = plus rouge). Glisser verticalement, Ctrl-clic = défaut.'),
  ('RESET', 'bouton', 'Remet à zéro les crêtes maintenues (aussi par clic sur une valeur de crête).'),
  ('MONO', 'on / off', 'Écoute en mono ; la mesure reste sur le signal stéréo.'),
  ('LINK', 'on / off', 'Les deux canaux affichent le plus fort des deux.'),
  ('AES17 +3', 'on / off', '+3 dB sur le RMS (un sinus lit la même valeur en RMS et en crête).'),
 ],
)
MT['EN'] = dict(
 sub="Peak / RMS / dynamic range meter",
 cap="The RM1982Meter panel (rendered from the plug-in code, green colour, default settings, no signal).",
 S=[
  ('1. Overview', [
   "<b>RM1982Meter</b> shows peak, RMS, <b>dynamic range</b> and stereo correlation at a glance, in the spirit of the TT Dynamic Range Meter. "
   "Useful on the master to see whether a mix is over-compressed, or on a track to check its levels.",
   "IMAGE",
   "BUL:<b>PEAK</b> (thin bar): sample peak per channel, 20 dB / 1.7 s fall, maximum in the box on the right.",
   "BUL:<b>RMS</b> (wide bar): 300 ms sliding RMS per channel.",
   "BUL:<b>DYN. RANGE</b>: maximum peak of the last 3 seconds minus the RMS of the last 3 seconds (centre bar). The lower the number, the more "
   "compressed the sound.",
   "BUL:<b>CORRELATION</b>: from −1 (out of phase) to +1 (mono).",
   "The audio is not changed (except with MONO). Zero latency.",
  ]),
  ('2. Installation', inst('EN', 'RM1982Meter', 'Utility', NOPRE_EN)),
  ('3. Controls', ['TABLE']),
  ('4. Mouse and keyboard', None),
  ('5. Guidelines', [
   "BUL:<b>DR 14 dB and above</b> (green): natural dynamics (acoustic, jazz, classical).",
   "BUL:<b>DR 9 to 14 dB</b>: well-mixed pop and rock.",
   "BUL:<b>DR below 6 dB</b> (red): very compressed; attacks suffer.",
   "These thresholds are set in COLOR THRESHOLDS to suit your taste and genre.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('COLOR THRESHOLDS', '3 thresholds per measure', 'Switch to yellow, orange, red. Defaults: PEAK −12 / −6 / −3 dBFS, RMS −18 / −12 / −9 dBFS, DR 14 / 9 / 6 dB (for DR, lower = redder). Drag vertically, Ctrl-click = default.'),
  ('RESET', 'button', 'Clears the held peaks (also by clicking a peak value).'),
  ('MONO', 'on / off', 'Mono monitoring; metering stays on the stereo signal.'),
  ('LINK', 'on / off', 'Both channels show the louder of the two.'),
  ('AES17 +3', 'on / off', '+3 dB on the RMS (a sine reads the same in RMS and peak).'),
 ],
)

# ================================================================ RM1982Trig
TG = dict(name='RM1982Trig', img='rm1982trig_face.png', version='1.8')
TG['FR'] = dict(
 sub="Conversion des coups audio en notes MIDI (trigger)",
 cap="La façade de RM1982Trig (rendu par le code du plug-in, couleur verte, réglages par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RM1982Trig</b> détecte les coups d'une piste audio (grosse caisse, caisse claire, tom…) et les transforme en <b>notes MIDI</b>, avec une "
   "vélocité qui suit la force du coup. On s'en sert pour doubler ou remplacer une batterie par des échantillons (RMsamaraDrums, RMoneshot, "
   "RMdrumachine…), ou pour enregistrer le MIDI d'une batterie acoustique.",
   "IMAGE",
   "L'écran montre les coups détectés (NOTES) et ceux annulés par le rejet (X = REJECT). La LED <b>TRIG</b> s'allume à chaque note, "
   "<b>LAST VELOCITY</b> affiche la dernière vélocité. Le MIDI entrant est transmis.",
   "<b>Latence</b> : exactement WINDOW (0,5 à 10 ms), compensée par REAPER pour l'audio et le MIDI.",
  ]),
  ('2. Installation', inst('FR', 'RM1982Trig', 'Utility', NOPRE_FR)),
  ('3. Réglages', ['TABLE']),
  ('4. Les entrées de rejet', [
   "Un micro de caisse claire entend aussi la grosse caisse et les toms. Envoyez les autres micros sur les entrées <b>3 à 8</b> de la piste et "
   "allumez les boutons <b>IN 3</b> à <b>IN 8</b> correspondants : un coup qui arrive en même temps sur une de ces entrées <b>annule la note</b> "
   "s'il est plus fort que le coup principal + <b>REJECT</b> dB. Une simple repisse, plus faible, ne bloque rien.",
  ]),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "<b>1.</b> Insérez RM1982Trig sur la piste de batterie, puis l'instrument (RMsamaraDrums, RMoneshot…) <b>juste après</b> sur la même "
   "piste, ou envoyez le MIDI vers sa piste. <b>2.</b> Réglez <b>NOTE</b> et <b>CHANNEL</b> sur ce que l'instrument attend (36 = grosse caisse "
   "en General MIDI). <b>3.</b> Baissez <b>THRESHOLD</b> jusqu'à ce que TRIG s'allume sur chaque coup, montez <b>MASK</b> s'il y a des "
   "doubles notes. <b>4.</b> Ajustez <b>DYN RANGE</b> et la courbe de vélocité.",
   "BUL:Coupez <b>AUDIO OUT</b> (MUTE) pour n'entendre que l'échantillon, ou gardez-le pour mélanger les deux.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('THRESHOLD', '−60 à 0 dBFS (déf. −24)', 'Niveau minimal d\'un coup.'),
  ('SENS', '0 à 100 % (déf. 50)', 'Sensibilité aux transitoires (montée demandée : 18 dB à 0 %, 2 dB à 100 %).'),
  ('MASK', '5 à 500 ms (déf. 50)', 'Temps mort après un coup (anti double note).'),
  ('WINDOW', '0,5 à 10 ms (déf. 2)', 'Fenêtre d\'analyse du coup (= latence).'),
  ('REJECT', '−24 à +24 dB (déf. 0)', 'Marge des entrées de rejet (§ 4).'),
  ('NOTE / CHANNEL', '0–127 / 1–16 (déf. 36 / 10)', 'Note et canal MIDI envoyés.'),
  ('LENGTH', '5 à 1000 ms (déf. 50)', 'Durée des notes.'),
  ('DYN RANGE', '6 à 60 dB (déf. 24)', 'Plage de niveau couverte par la vélocité, à partir du seuil.'),
  ('PEAK / RMS', 'boutons', 'Mesure de niveau pour la vélocité.'),
  ('VELOCITY CURVE', 'LINEAR, LOG, EXP, LOUD, S-CURVE', 'Courbe de vélocité.'),
  ('AUDIO OUT / MUTE', '−60 (coupé) à +6 dB', 'Volume du son d\'origine en sortie.'),
 ],
)
TG['EN'] = dict(
 sub="Audio hits to MIDI notes (trigger)",
 cap="The RM1982Trig panel (rendered from the plug-in code, green colour, default settings, no signal).",
 S=[
  ('1. Overview', [
   "<b>RM1982Trig</b> detects the hits of an audio track (kick, snare, tom…) and turns them into <b>MIDI notes</b>, with a velocity that "
   "follows the hit's strength. Use it to double or replace drums with samples (RMsamaraDrums, RMoneshot, RMdrumachine…), or to record the "
   "MIDI of an acoustic kit.",
   "IMAGE",
   "The display shows the detected hits (NOTES) and those cancelled by rejection (X = REJECT). The <b>TRIG</b> LED lights on each note, "
   "<b>LAST VELOCITY</b> shows the last velocity. Incoming MIDI is passed through.",
   "<b>Latency</b>: exactly WINDOW (0.5 to 10 ms), compensated by REAPER for audio and MIDI.",
  ]),
  ('2. Installation', inst('EN', 'RM1982Trig', 'Utility', NOPRE_EN)),
  ('3. Controls', ['TABLE']),
  ('4. Reject inputs', [
   "A snare mic also hears the kick and toms. Send the other mics to track inputs <b>3 to 8</b> and turn on the matching <b>IN 3</b> to "
   "<b>IN 8</b> buttons: a hit arriving at the same time on one of these inputs <b>cancels the note</b> if it is louder than the main hit + "
   "<b>REJECT</b> dB. Plain, weaker bleed blocks nothing.",
  ]),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "<b>1.</b> Insert RM1982Trig on the drum track, then the instrument (RMsamaraDrums, RMoneshot…) <b>right after it</b> on the same track, or "
   "send the MIDI to its track. <b>2.</b> Set <b>NOTE</b> and <b>CHANNEL</b> to what the instrument expects (36 = kick in General MIDI). "
   "<b>3.</b> Lower <b>THRESHOLD</b> until TRIG lights on every hit, raise <b>MASK</b> if you get double notes. <b>4.</b> Adjust <b>DYN RANGE</b> "
   "and the velocity curve.",
   "BUL:Mute <b>AUDIO OUT</b> (MUTE) to hear only the sample, or keep it to blend both.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('THRESHOLD', '−60 to 0 dBFS (def. −24)', 'Minimum level of a hit.'),
  ('SENS', '0 to 100 % (def. 50)', 'Transient sensitivity (required rise: 18 dB at 0 %, 2 dB at 100 %).'),
  ('MASK', '5 to 500 ms (def. 50)', 'Dead time after a hit (no double notes).'),
  ('WINDOW', '0.5 to 10 ms (def. 2)', 'Hit analysis window (= latency).'),
  ('REJECT', '−24 to +24 dB (def. 0)', 'Reject input margin (§ 4).'),
  ('NOTE / CHANNEL', '0–127 / 1–16 (def. 36 / 10)', 'MIDI note and channel sent.'),
  ('LENGTH', '5 to 1000 ms (def. 50)', 'Note length.'),
  ('DYN RANGE', '6 to 60 dB (def. 24)', 'Level range covered by velocity, starting at the threshold.'),
  ('PEAK / RMS', 'buttons', 'Level measurement for velocity.'),
  ('VELOCITY CURVE', 'LINEAR, LOG, EXP, LOUD, S-CURVE', 'Velocity curve.'),
  ('AUDIO OUT / MUTE', '−60 (off) to +6 dB', 'Original sound volume at the output.'),
 ],
)

# ================================================================ RM1982gen
GE = dict(name='RM1982gen', img='rm1982gen_face.png', version='1.7')
GE['FR'] = dict(
 sub="Générateur déclenché par l'entrée (tone gate)",
 cap="La façade de RM1982gen (rendu par le code du plug-in, couleur verte, réglages par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RM1982gen</b> ouvre un <b>générateur</b> (sinus, carré, dent de scie, bruit rose ou blanc) chaque fois que le signal d'entrée dépasse "
   "un seuil. Usage classique : un sub sous une grosse caisse, une tonalité sous une caisse claire, du bruit pour donner du « grain » aux "
   "coups. Avec DYNAMIC PITCH, le sub glisse vers le grave comme une 808.",
   "IMAGE",
   "Quand l'entrée dépasse <b>THRESHOLD</b>, le générateur s'ouvre en <b>FADE IN</b> ; quand elle reste sous le seuil plus longtemps que "
   "<b>HOLD</b>, il se referme en <b>FADE OUT</b>. La phase repart de zéro à chaque coup : l'attaque est identique à chaque fois. Latence "
   "nulle, écrêteur caché à 0 dBFS.",
   "Réécrit d'après <b>Tone Gate</b> de remaincalm.org (licence GPL) ; RM1982gen reste sous la même licence.",
  ]),
  ('2. Installation', inst('FR', 'RM1982gen', 'Utility', NOPRE_FR)),
  ('3. Réglages', ['TABLE']),
  ('4. Souris et clavier', None),
  ('5. Bien démarrer', [
   "BUL:<b>Sub sous la grosse caisse</b> : SINE, FREQ 50 à 60 Hz (ou sur la tonalité du morceau), DYNAMIC PITCH /2, FADE OUT 200 à 400 ms, "
   "WET −15 à −6 dB, DRY 0 dB.",
   "BUL:<b>Caisse claire plus grosse</b> : PINK NOISE, LOWPASS 6 à 8 kHz, HIGHPASS 200 Hz, FADE OUT 100 à 150 ms.",
   "BUL:Le générateur se déclenche sur ce qui passe le seuil : réglez THRESHOLD en regardant l'afficheur INPUT / THRESHOLD et la LED GATE.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('WAVEFORM', 'SINE, SQUARE, SAW, PINK NOISE, WHITE NOISE', 'Forme du générateur (dent de scie anti-repliement).'),
  ('DYNAMIC PITCH', 'NORMAL, ÷1,18 à ÷4, ×1,18 à ×4', 'À chaque coup, la fréquence glisse de FREQ vers FREQ × rapport en FADE OUT ms (80 Hz, ÷2, 200 ms : 80 → 40 Hz).'),
  ('WET / DRY', '−120 à +6 dB (déf. −15 / 0)', 'Volume du générateur / du son d\'origine.'),
  ('FREQ', '20 à 400 Hz (déf. 80)', 'Fréquence du générateur.'),
  ('HIGHPASS / LOWPASS', 'OFF–500 Hz / 50 Hz–15 kHz', 'Filtres 12 dB/oct sur le générateur.'),
  ('THRESHOLD', '−80 à 0 dB (déf. −20)', 'Seuil de déclenchement.'),
  ('HOLD', '1 à 4000 ms (déf. 50)', 'Temps sous le seuil avant fermeture.'),
  ('FADE IN / FADE OUT', '1–100 ms / 1–1000 ms', 'Ouverture et fermeture (déf. 10 / 100 ms).'),
 ],
)
GE['EN'] = dict(
 sub="Input-triggered generator (tone gate)",
 cap="The RM1982gen panel (rendered from the plug-in code, green colour, default settings, no signal).",
 S=[
  ('1. Overview', [
   "<b>RM1982gen</b> opens a <b>generator</b> (sine, square, saw, pink or white noise) every time the input signal goes above a threshold. "
   "Classic uses: a sub under a kick, a tone under a snare, noise to give hits some \"grain\". With DYNAMIC PITCH, the sub glides down like an 808.",
   "IMAGE",
   "When the input goes above <b>THRESHOLD</b>, the generator opens with <b>FADE IN</b>; when it stays below the threshold longer than "
   "<b>HOLD</b>, it closes with <b>FADE OUT</b>. The phase restarts at zero on each hit: the attack is identical every time. Zero latency, "
   "hidden clipper at 0 dBFS.",
   "Rewritten from <b>Tone Gate</b> by remaincalm.org (GPL licence); RM1982gen stays under the same licence.",
  ]),
  ('2. Installation', inst('EN', 'RM1982gen', 'Utility', NOPRE_EN)),
  ('3. Controls', ['TABLE']),
  ('4. Mouse and keyboard', None),
  ('5. Getting started', [
   "BUL:<b>Sub under the kick</b>: SINE, FREQ 50 to 60 Hz (or the song's key), DYNAMIC PITCH /2, FADE OUT 200 to 400 ms, WET −15 to −6 dB, DRY 0 dB.",
   "BUL:<b>Bigger snare</b>: PINK NOISE, LOWPASS 6 to 8 kHz, HIGHPASS 200 Hz, FADE OUT 100 to 150 ms.",
   "BUL:The generator triggers on whatever passes the threshold: set THRESHOLD while watching the INPUT / THRESHOLD display and the GATE LED.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('WAVEFORM', 'SINE, SQUARE, SAW, PINK NOISE, WHITE NOISE', 'Generator shape (anti-aliased saw).'),
  ('DYNAMIC PITCH', 'NORMAL, ÷1.18 to ÷4, ×1.18 to ×4', 'On each hit, the frequency glides from FREQ to FREQ × ratio in FADE OUT ms (80 Hz, ÷2, 200 ms: 80 → 40 Hz).'),
  ('WET / DRY', '−120 to +6 dB (def. −15 / 0)', 'Generator / original sound volume.'),
  ('FREQ', '20 to 400 Hz (def. 80)', 'Generator frequency.'),
  ('HIGHPASS / LOWPASS', 'OFF–500 Hz / 50 Hz–15 kHz', '12 dB/oct filters on the generator.'),
  ('THRESHOLD', '−80 to 0 dB (def. −20)', 'Trigger threshold.'),
  ('HOLD', '1 to 4000 ms (def. 50)', 'Time below the threshold before closing.'),
  ('FADE IN / FADE OUT', '1–100 ms / 1–1000 ms', 'Opening and closing (def. 10 / 100 ms).'),
 ],
)

# ================================================================ RM1982width
WD = dict(name='RM1982width', img='rm1982width_face.png', version='1.4')
WD['FR'] = dict(
 sub="Largeur stéréo par niveaux milieu / côtés",
 cap="La façade de RM1982width (rendu par le code du plug-in, couleur verte, réglages par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RM1982width</b> règle la largeur stéréo : le signal est séparé en <b>milieu</b> (L+R) et <b>côtés</b> (L−R), chacun a son niveau, puis il "
   "revient en gauche / droite. L'afficheur <b>WIDTH</b> donne le niveau des côtés par rapport au milieu, le mètre de corrélation montre le "
   "résultat. Latence nulle, pas d'écrêteur.",
   "IMAGE",
  ]),
  ('2. Installation', inst('FR', 'RM1982width', 'Utility', NOPRE_FR)),
  ('3. Réglages', ['TABLE']),
  ('4. Souris et clavier', None),
  ('5. Bien démarrer', [
   "BUL:<b>Élargir</b> : SIDE +2 à +4 dB. Vérifiez la corrélation : si elle passe sous 0, le mix risque de perdre en mono.",
   "BUL:<b>Resserrer</b> une overhead ou une nappe trop large : SIDE −3 à −6 dB.",
   "BUL:<b>Vérifier le mono</b> : SIDE au minimum (OFF).",
   "BUL:<b>Grave en mono</b> : placez RM1982width sur une bande grave d'un multibande ou après un séparateur de fréquences.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('MID', 'OFF (−60) à +12 dB (déf. 0)', 'Niveau du milieu ; plus bas = plus large, OFF = côtés seuls.'),
  ('SIDE', 'OFF (−60) à +12 dB (déf. 0)', 'Niveau des côtés ; plus bas = plus étroit (OFF = mono), plus haut = plus large.'),
  ('SWAP L/R', 'on / off', 'Échange gauche et droite (fondu sans clic de 10 ms).'),
 ],
)
WD['EN'] = dict(
 sub="Stereo width by mid / side levels",
 cap="The RM1982width panel (rendered from the plug-in code, green colour, default settings, no signal).",
 S=[
  ('1. Overview', [
   "<b>RM1982width</b> sets the stereo width: the signal is split into <b>mid</b> (L+R) and <b>side</b> (L−R), each gets its own level, then it "
   "goes back to left / right. The <b>WIDTH</b> readout gives the side level relative to the mid, the correlation meter shows the result. "
   "Zero latency, no clipper.",
   "IMAGE",
  ]),
  ('2. Installation', inst('EN', 'RM1982width', 'Utility', NOPRE_EN)),
  ('3. Controls', ['TABLE']),
  ('4. Mouse and keyboard', None),
  ('5. Getting started', [
   "BUL:<b>Widen</b>: SIDE +2 to +4 dB. Check the correlation: if it drops below 0, the mix may lose out in mono.",
   "BUL:<b>Narrow</b> an overhead pair or a pad that is too wide: SIDE −3 to −6 dB.",
   "BUL:<b>Check mono</b>: SIDE fully down (OFF).",
   "BUL:<b>Mono lows</b>: put RM1982width on a low band of a multiband or after a crossover.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('MID', 'OFF (−60) to +12 dB (def. 0)', 'Mid level; lower = wider, OFF = side only.'),
  ('SIDE', 'OFF (−60) to +12 dB (def. 0)', 'Side level; lower = narrower (OFF = mono), higher = wider.'),
  ('SWAP L/R', 'on / off', 'Swaps left and right (click-free 10 ms crossfade).'),
 ],
)

# ================================================================ RMautomix
AM = dict(name='RMautomix', img='rmautomix_face.png', version='1.0')
AM['FR'] = dict(
 sub="Gestionnaire de mix et de headroom (rider intelligent)",
 cap="La façade de RMautomix (rendu par le code du plug-in, couleur verte, plan LEAD, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RMautomix</b> s'insère sur plusieurs pistes qui <b>communiquent entre elles</b>. Chaque piste reçoit un <b>plan</b>, du plus important "
   "au moins important : <b>A LEAD</b>, <b>B FEATURE</b>, <b>C SUPPORT</b>, <b>D BED</b>. Quand une piste importante joue, les pistes moins "
   "importantes lui font de la place, seulement dans les octaves que vous choisissez. Pour un podcast, une conférence, un mix live ou un "
   "mix de voix et de musique.",
   "IMAGE",
   "BUL:<b>LEAD</b> a une <b>porte de silence</b> : quand la piste reste la plupart du temps sous THRESHOLD pendant HOLD, son fader descend au "
   "FLOOR ; dès qu'elle reparle, il revient à 0 dB (réveil à l'échantillon près). Une piste LEAD n'est jamais baissée par les autres.",
   "BUL:<b>FEATURE, SUPPORT, BED</b> n'ont pas de porte : elles se baissent, octave par octave, quand un plan plus important est actif.",
   "Le découpage en 10 octaves (filtres 48 dB/oct, frontières de 62,5 Hz à 16 kHz) se recombine parfaitement : sans réduction, le son est "
   "intact. Les faders d'octave montrent la réduction en cours.",
  ]),
  ('2. Installation', inst('FR', 'RMautomix', 'Utility', NOPRE_FR)),
  ('3. Réglages', ['TABLE']),
  ('4. La matrice MAKES ROOM FOR', [
   "Sur une piste FEATURE, SUPPORT ou BED, la matrice a une ligne par plan plus important et une colonne par octave. <b>Clic sur une case</b> : "
   "cette octave se libère quand ce plan est actif. <b>Clic sur le nom d'un plan</b> : toutes les octaves ou aucune. Aucune case cochée = pas "
   "de réduction.",
   "La réduction d'une octave vaut <b>DEPTH</b> × le nombre de plans actifs qui la visent, plafonnée à <b>CEILING</b>, avec un mouvement en S "
   "de durée <b>SPEED</b>.",
  ]),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "<b>1.</b> Insérez RMautomix sur chaque piste concernée. <b>2.</b> Voix principale(s) en <b>LEAD</b> (touche A), invités ou instrument "
   "solo en <b>FEATURE</b>, accompagnement en <b>SUPPORT</b>, musique de fond en <b>BED</b>. <b>3.</b> Sur les LEAD, réglez THRESHOLD (ligne "
   "rouge sur le graphe) juste au-dessus du bruit de fond. <b>4.</b> Sur les autres, cochez les octaves de la voix (environ 250 Hz à 4 kHz) pour LEAD.",
   "BUL:<b>Podcast</b> : chaque micro en LEAD avec FLOOR −20 à −60 dB : seuls les micros qui parlent restent ouverts.",
   "BUL:<b>Musique sous une voix</b> : la musique en BED, DEPTH 3 dB, CEILING 6 à 9 dB, octaves 500 Hz à 4 kHz libérées pour LEAD.",
  ]),
  ('7. Questions fréquentes', [
   "QA:LIVE ou LOOK-AHEAD ?|LIVE = latence nulle. LOOK-AHEAD = le fader s'ouvre avant la parole, avec une latence de HOLD/2 compensée par "
   "REAPER : pour le mixage seulement.",
   "QA:Les instances ne se voient pas.|Elles se retrouvent automatiquement dans le même projet ouvert ; la ligne LINKED indique combien "
   "d'instances sont reliées.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('MIX PLANE', 'A LEAD / B FEATURE / C SUPPORT / D BED', 'Plan de la piste (touches A à D).'),
  ('MODE', 'LIVE / LOOK-AHEAD', 'Porte du LEAD sans latence, ou avec anticipation (latence HOLD/2).'),
  ('HOLD', '0,5 à 1,5 s (déf. 1)', 'Fenêtre de décision : la piste est active si elle dépasse le seuil la majorité du temps.'),
  ('THRESHOLD', '−90 à 0 dBFS (déf. −48)', 'Seuil d\'activité (aussi en glissant la ligne rouge du graphe).'),
  ('SPEED', '0,5 à 5 s (déf. 3)', 'Durée des mouvements de fader.'),
  ('FLOOR', 'MUTE (−80) à 0 dB (déf. −60)', 'Niveau d\'une piste LEAD inactive.'),
  ('DEPTH / CEILING', '0–12 dB / 0–18 dB (déf. 3 / 9)', 'Réduction par plan actif / réduction maximale par octave.'),
  ('OUTPUT', '−20 à +20 dB', 'Gain de sortie.'),
 ],
)
AM['EN'] = dict(
 sub="Mix and headroom manager (smart rider)",
 cap="The RMautomix panel (rendered from the plug-in code, green colour, LEAD plane, no signal).",
 S=[
  ('1. Overview', [
   "<b>RMautomix</b> goes on several tracks that <b>talk to each other</b>. Each track gets a <b>plane</b>, from most to least important: "
   "<b>A LEAD</b>, <b>B FEATURE</b>, <b>C SUPPORT</b>, <b>D BED</b>. When an important track plays, less important tracks make room for it, "
   "only in the octaves you choose. For a podcast, a conference, a live mix or a voice-and-music mix.",
   "IMAGE",
   "BUL:<b>LEAD</b> has a <b>silence gate</b>: when the track stays mostly below THRESHOLD over HOLD, its fader goes down to FLOOR; as soon as it "
   "speaks again, it comes back to 0 dB (sample-accurate wake-up). A LEAD track is never lowered by the others.",
   "BUL:<b>FEATURE, SUPPORT, BED</b> have no gate: they are lowered, octave by octave, when a more important plane is active.",
   "The 10-octave split (48 dB/oct filters, boundaries from 62.5 Hz to 16 kHz) recombines perfectly: with no reduction, the sound is "
   "untouched. The octave faders show the current reduction.",
  ]),
  ('2. Installation', inst('EN', 'RMautomix', 'Utility', NOPRE_EN)),
  ('3. Controls', ['TABLE']),
  ('4. The MAKES ROOM FOR matrix', [
   "On a FEATURE, SUPPORT or BED track, the matrix has one row per more important plane and one column per octave. <b>Click a cell</b>: that "
   "octave is freed when that plane is active. <b>Click a plane name</b>: all octaves or none. No cell ticked = no reduction.",
   "An octave's reduction equals <b>DEPTH</b> × the number of active planes targeting it, capped at <b>CEILING</b>, with an S-shaped "
   "movement lasting <b>SPEED</b>.",
  ]),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "<b>1.</b> Insert RMautomix on every track involved. <b>2.</b> Main voice(s) as <b>LEAD</b> (key A), guests or solo instrument as "
   "<b>FEATURE</b>, accompaniment as <b>SUPPORT</b>, background music as <b>BED</b>. <b>3.</b> On LEAD tracks, set THRESHOLD (red line on the "
   "graph) just above the background noise. <b>4.</b> On the others, tick the voice octaves (about 250 Hz to 4 kHz) for LEAD.",
   "BUL:<b>Podcast</b>: each mic as LEAD with FLOOR −20 to −60 dB: only the mics that speak stay open.",
   "BUL:<b>Music under a voice</b>: music as BED, DEPTH 3 dB, CEILING 6 to 9 dB, octaves 500 Hz to 4 kHz freed for LEAD.",
  ]),
  ('7. FAQ', [
   "QA:LIVE or LOOK-AHEAD?|LIVE = zero latency. LOOK-AHEAD = the fader opens before speech, with HOLD/2 latency compensated by REAPER: for "
   "mixing only.",
   "QA:The instances do not see each other.|They find each other automatically in the same open project; the LINKED line shows how many "
   "instances are linked.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('MIX PLANE', 'A LEAD / B FEATURE / C SUPPORT / D BED', 'Track plane (keys A to D).'),
  ('MODE', 'LIVE / LOOK-AHEAD', 'LEAD gate with no latency, or with look-ahead (HOLD/2 latency).'),
  ('HOLD', '0.5 to 1.5 s (def. 1)', 'Decision window: the track is active if it is above the threshold most of the time.'),
  ('THRESHOLD', '−90 to 0 dBFS (def. −48)', 'Activity threshold (also by dragging the red line on the graph).'),
  ('SPEED', '0.5 to 5 s (def. 3)', 'Fader movement time.'),
  ('FLOOR', 'MUTE (−80) to 0 dB (def. −60)', 'Level of an inactive LEAD track.'),
  ('DEPTH / CEILING', '0–12 dB / 0–18 dB (def. 3 / 9)', 'Reduction per active plane / maximum reduction per octave.'),
  ('OUTPUT', '−20 to +20 dB', 'Output gain.'),
 ],
)

# ================================================================ RMstereoencode
SE = dict(name='RMstereoencode', img='rmstereoencode_face.png', version='1.4')
SE['FR'] = dict(
 sub="Encodeur / décodeur milieu-côtés (M/S)",
 cap="La façade de RMstereoencode (rendu par le code du plug-in, couleur verte, réglages par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RMstereoencode</b> encode, décode et retravaille l'image stéréo en <b>milieu / côtés</b> (M/S, technique Blumlein). Il sert à décoder "
   "un couple de micros M/S, à préparer un traitement M/S (encodeur → plug-ins → décodeur), ou simplement à régler et panoramiquer le milieu "
   "et les côtés séparément.",
   "IMAGE",
   "Le mètre de corrélation montre l'image gauche / droite obtenue (+1 mono, 0 large, −1 en opposition de phase). Latence nulle. "
   "D'après le JSFX « Blumlein processing and M/S manipulation ».",
  ]),
  ('2. Installation', inst('FR', 'RMstereoencode', 'Utility', NOPRE_FR)),
  ('3. Réglages', ['TABLE']),
  ('4. Souris et clavier', None),
  ('5. Bien démarrer', [
   "BUL:<b>Décoder un couple M/S</b> : micro M sur le canal gauche, micro S (figure en 8) sur le droit ; INPUT <b>M / S</b>, OUTPUT <b>L / R</b> ; "
   "SIDE GAIN règle la largeur.",
   "BUL:<b>Traiter en M/S</b> : un premier RMstereoencode en L / R → M / S, vos plug-ins (le canal gauche = milieu, le droit = côtés), puis un "
   "second en M / S → L / R.",
   "BUL:<b>Inverser gauche et droite</b> : OUTPUT <b>R / L</b>.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('INPUT / OUTPUT', 'L / R, M / S, S / M, R / L', 'Format d\'entrée et de sortie (M / S = milieu à gauche, côtés à droite ; S / M = l\'inverse ; R / L = stéréo inversée).'),
  ('MID GAIN / PAN', 'OFF (−60) à +18 dB / L à R', 'Niveau et position du milieu.'),
  ('SIDE GAIN / PAN', 'OFF (−60) à +24 dB / L à R', 'Niveau et position des côtés.'),
  ('SIDE POLARITY', 'NORMAL / FLIPPED', 'Inverse la polarité des côtés (échange les côtés gauche et droit de l\'image).'),
 ],
)
SE['EN'] = dict(
 sub="Mid-side (M/S) encoder / decoder",
 cap="The RMstereoencode panel (rendered from the plug-in code, green colour, default settings, no signal).",
 S=[
  ('1. Overview', [
   "<b>RMstereoencode</b> encodes, decodes and reshapes the stereo image as <b>mid / side</b> (M/S, Blumlein technique). Use it to decode an M/S "
   "microphone pair, to set up M/S processing (encoder → plug-ins → decoder), or simply to set and pan the mid and side separately.",
   "IMAGE",
   "The correlation meter shows the resulting left / right image (+1 mono, 0 wide, −1 out of phase). Zero latency. Based on the \"Blumlein "
   "processing and M/S manipulation\" JSFX.",
  ]),
  ('2. Installation', inst('EN', 'RMstereoencode', 'Utility', NOPRE_EN)),
  ('3. Controls', ['TABLE']),
  ('4. Mouse and keyboard', None),
  ('5. Getting started', [
   "BUL:<b>Decode an M/S pair</b>: M mic on the left channel, S mic (figure-8) on the right; INPUT <b>M / S</b>, OUTPUT <b>L / R</b>; SIDE GAIN "
   "sets the width.",
   "BUL:<b>Process in M/S</b>: a first RMstereoencode L / R → M / S, your plug-ins (left channel = mid, right = side), then a second one M / S → L / R.",
   "BUL:<b>Swap left and right</b>: OUTPUT <b>R / L</b>.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('INPUT / OUTPUT', 'L / R, M / S, S / M, R / L', 'Input and output format (M / S = mid left, side right; S / M = the reverse; R / L = swapped stereo).'),
  ('MID GAIN / PAN', 'OFF (−60) to +18 dB / L to R', 'Mid level and position.'),
  ('SIDE GAIN / PAN', 'OFF (−60) to +24 dB / L to R', 'Side level and position.'),
  ('SIDE POLARITY', 'NORMAL / FLIPPED', 'Flips the side polarity (swaps the left and right sides of the image).'),
 ],
)

# ================================================================ RMtimeadjust
TA = dict(name='RMtimeadjust', img='rmtimeadjust_face.png', version='1.2')
TA['FR'] = dict(
 sub="Recalage temporel, retard positif ou négatif",
 cap="La façade de RMtimeadjust (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RMtimeadjust</b> décale une piste dans le temps : plus tard (retard positif) ou <b>plus tôt</b> (retard négatif). Il sert à aligner des "
   "micros (grosse caisse intérieure et extérieure, DI et micro d'ampli, overheads), à compenser un retard de traitement, ou à corriger la "
   "polarité.",
   "IMAGE",
   "Le total s'affiche en millisecondes, en échantillons et en <b>distance équivalente</b> (son à 343 m/s) : 1 ms ≈ 34 cm. Un total négatif "
   "utilise la compensation de latence de REAPER : la piste est avancée et le reste du projet reste synchronisé. D'après le JSFX Cockos "
   "« Time Adjustment Delay ».",
  ]),
  ('2. Installation', inst('FR', 'RMtimeadjust', 'Utility', NOPRE_FR)),
  ('3. Réglages', ['TABLE']),
  ('4. Souris et clavier', [
   "BUL:<b>Glisser</b> sur un afficheur (Maj = fin), <b>molette</b>, <b>Ctrl-clic</b> = 0, <b>double-clic</b> = saisie au clavier.",
   "BUL:Double-clic sur le nom du plug-in : vert ou orange. Coin de la fenêtre : taille de la façade.",
  ]),
  ('5. Bien démarrer', [
   "BUL:<b>Aligner deux micros</b> : zoomez sur un coup dans REAPER, mesurez l'écart entre les deux pistes et réglez le retard sur la piste en "
   "avance (ou un retard négatif sur celle en retard). Comparez ensuite avec POLARITY inversé : gardez la position qui donne le plus de grave.",
   "BUL:<b>Distance connue</b> : un micro 1 m plus loin a environ 2,9 ms de retard.",
  ]),
  ('6. Questions fréquentes', [
   "QA:Le retard négatif ne marche pas en direct.|C'est normal : on ne peut pas avancer un son qui n'est pas encore arrivé. En écoute d'entrée "
   "(monitoring), seul un retard positif s'applique.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('DELAY (ms)', '−1000 à +1000 ms', 'Retard en millisecondes (pas de 0,01 ms).'),
  ('ADDITIONAL (samples)', '−40000 à +40000', 'Retard supplémentaire en échantillons, ajouté au précédent.'),
  ('POLARITY', 'NORMAL / INVERTED', 'Inversion de polarité.'),
 ],
)
TA['EN'] = dict(
 sub="Time alignment, positive or negative delay",
 cap="The RMtimeadjust panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RMtimeadjust</b> moves a track in time: later (positive delay) or <b>earlier</b> (negative delay). Use it to align mics (kick in and "
   "out, DI and amp mic, overheads), to make up for a processing delay, or to fix polarity.",
   "IMAGE",
   "The total is shown in milliseconds, samples and <b>equivalent distance</b> (sound at 343 m/s): 1 ms ≈ 34 cm. A negative total uses "
   "REAPER's latency compensation: the track is advanced and the rest of the project stays in sync. Based on the Cockos \"Time Adjustment "
   "Delay\" JSFX.",
  ]),
  ('2. Installation', inst('EN', 'RMtimeadjust', 'Utility', NOPRE_EN)),
  ('3. Controls', ['TABLE']),
  ('4. Mouse and keyboard', [
   "BUL:<b>Drag</b> a display (Shift = fine), <b>mouse wheel</b>, <b>Ctrl-click</b> = 0, <b>double-click</b> = keyboard entry.",
   "BUL:Double-click the plug-in name: green or orange. Window corner: panel size.",
  ]),
  ('5. Getting started', [
   "BUL:<b>Align two mics</b>: zoom on a hit in REAPER, measure the gap between the two tracks and set the delay on the early track (or a "
   "negative delay on the late one). Then compare with POLARITY inverted: keep whichever gives the most low end.",
   "BUL:<b>Known distance</b>: a mic 1 m further away is about 2.9 ms late.",
  ]),
  ('6. FAQ', [
   "QA:Negative delay does not work live.|That is normal: a sound that has not arrived yet cannot be advanced. With input monitoring, only a "
   "positive delay applies.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('DELAY (ms)', '−1000 to +1000 ms', 'Delay in milliseconds (0.01 ms steps).'),
  ('ADDITIONAL (samples)', '−40000 to +40000', 'Extra delay in samples, added to the above.'),
  ('POLARITY', 'NORMAL / INVERTED', 'Polarity inversion.'),
 ],
)

for n in ('RM1982Gain', 'RM1982Meter', 'RM1982Trig', 'RM1982gen', 'RM1982width', 'RMautomix', 'RMstereoencode'):
    KB[n] = (ALL, ALL_EN)
KB['RM1982Meter'] = ("Les seuils de couleur sont saisissables (double-clic sur une valeur).", "Colour thresholds are typable (double-click a value).")
TM.update({
 'RM1982Gain': ('', ''), 'RM1982Trig': ('', ''), 'RM1982gen': ('', ''), 'RM1982width': ('', ''), 'RMautomix': ('', ''),
 'RMstereoencode': ('', ''), 'RMtimeadjust': ("Cockos et REAPER sont des marques de Cockos Incorporated.", "Cockos and REAPER are trademarks of Cockos Incorporated."),
 'RM1982Meter': ("TT Dynamic Range Meter est un outil du Pleasurize Music Foundation.", "TT Dynamic Range Meter is a tool of the Pleasurize Music Foundation."),
})

if __name__ == '__main__':
    for P in (GN, MT, TG, GE, WD, AM, SE, TA):
        for lang in ('FR', 'EN'): print(build(P, lang))
