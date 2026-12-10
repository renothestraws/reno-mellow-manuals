# Manuels RM1982Gate, RM1982Transient, RM1982dynawindow, RM33609, RM9000JDYN, RMEL8 (FR / EN)
# python3 make_manual_dyn4.py (dans plugins/) ; mise en page et textes communs de make_manual_dyn.py
from make_manual_dyn import install_fr, install_en, CAL_FR, CAL_EN, KB, TM, build
from make_manual_dyn2 import presets_fr, presets_en
from make_manual_dyn3 import SC_FR, SC_EN, NOPRE_FR, NOPRE_EN

def cal(lang, n, extra):
    return [p % n if '%s' in p else p for p in (CAL_FR if lang == 'FR' else CAL_EN)] + [extra]

# ================================================================ RM1982Gate
PG = "<b>Snare Start</b>, <b>Kick Start</b>, <b>Tom Start</b>, <b>All Around Expander</b>"
GATE = dict(name='RM1982Gate', img='rm1982gate_face.png', version='1.10')
GATE['FR'] = dict(
 sub="Porte de bruit / expandeur de la série 1982",
 cap="La façade de RM1982Gate (rendu par le code du plug-in, couleur verte, réglages par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RM1982Gate</b> est une porte de bruit (gate) et un expandeur vers le bas : il baisse ou coupe le signal quand il passe sous un seuil. "
   "On s'en sert pour nettoyer les micros de batterie entre les coups, retirer le souffle d'une prise, ou raccourcir la queue d'un son. "
   "Avec un ratio faible, c'est un expandeur doux qui creuse simplement les passages calmes.",
   "IMAGE",
   "L'écran montre le niveau d'entrée (gris), de sortie (cyan) et la réduction (ambre), les seuils <b>OPEN</b> et <b>CLOSE</b> en pointillés "
   "et la courbe de transfert en petit. La LED <b>OPEN</b> sous le seuil s'allume quand la porte est ouverte.",
   "<b>Latence</b> : nulle, sauf avec LOOKAHEAD (exactement sa durée, compensée par REAPER).",
  ]),
  ('2. Installation', install_fr('RM1982Gate') + [presets_fr(PG)]),
  ('3. Réglages', ['TABLE']),
  ('4. Seuil, CLOSE, ratio et range', [
   "BUL:La porte s'ouvre au-dessus de <b>THRESHOLD</b> et se referme sous THRESHOLD moins <b>CLOSE</b> (−40 dBFS et 6 dB : fermeture à "
   "−46 dBFS). Cet écart évite que la porte « batte » autour du seuil.",
   "BUL:<b>RATIO</b> : à 4:1, chaque dB sous le seuil devient 4 dB plus bas. Vers 5:1 et au-delà on se rapproche d'une porte ; <b>inf</b> = porte franche.",
   "BUL:<b>RANGE</b> fixe la réduction maximale : 10 à 20 dB sonnent plus naturel qu'une coupure totale.",
   "BUL:<b>MIX</b> mélange le signal traité au signal d'origine : une autre façon de garder un peu d'air.",
  ]),
  ('5. Side-chain', [
   "BUL:<b>SC HPF</b> et <b>SC LPF</b> filtrent seulement la détection : sur une grosse caisse, un SC LPF bas empêche les cymbales d'ouvrir la porte.",
   "BUL:<b>AUDITION</b> fait entendre le signal de détection filtré.",
   "BUL:" + SC_FR.replace("le bouton EXT", "le bouton EXT 3/4"),
  ]),
  ('6. Souris et clavier', None),
  ('7. Bien démarrer', [
   "<b>1.</b> Partez d'un preset proche. <b>2.</b> Réglez <b>THRESHOLD</b> pour que la LED OPEN s'allume sur chaque coup, pas sur le bruit "
   "de fond. <b>3.</b> Ajustez <b>HOLD</b> et <b>RELEASE</b> pour garder la queue naturelle. <b>4.</b> Dosez avec <b>RANGE</b>.",
   "BUL:<b>Batterie</b> : RATIO inf, ATTACK 0,1 à 1 ms, HOLD 20 à 50 ms, RELEASE 80 à 200 ms, LOOKAHEAD 1 à 2 ms.",
   "BUL:<b>Voix, guitare (souffle)</b> : RATIO 2:1 à 3:1, RANGE 6 à 12 dB, RELEASE 200 à 500 ms.",
   "Pour garder le grave d'un micro et ne nettoyer que l'aigu, voyez <b>RM1982debleed</b>.",
  ]),
  ('8. Questions fréquentes', [
   "QA:Le début des coups est coupé.|Raccourcissez ATTACK ou ajoutez 1 à 3 ms de LOOKAHEAD.",
   "QA:La porte claque ou bat.|Augmentez CLOSE ou HOLD, adoucissez avec KNEE.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('THRESHOLD', '−80 à 0 dBFS (déf. −40)', 'Niveau d\'ouverture.'),
  ('CLOSE', '0 à 24 dB (déf. 3)', 'Hystérésis entre ouverture et fermeture.'),
  ('RATIO', '1:1 à inf (déf. 10:1)', 'Expansion sous le seuil ; inf = porte franche.'),
  ('RANGE', '0 à 100 dB (déf. 40)', 'Réduction maximale.'),
  ('KNEE', '0 à 30 dB (déf. 6)', 'Coude doux sous le seuil.'),
  ('LOOKAHEAD', '0 à 10 ms (déf. OFF)', 'Pré-ouverture (latence égale, compensée).'),
  ('ATTACK / HOLD / RELEASE', '0,01–250 ms / 0–250 ms / 5 ms–5 s', 'Ouverture, durée minimale ouverte, fermeture (déf. 0,5 ms / 20 ms / 120 ms).'),
  ('MIX', '0 à 100 % (déf. 100)', 'Mélange sec (DRY) / traité (WET).'),
  ('OUTPUT', '−20 à +20 dB (déf. 0)', 'Gain de sortie.'),
  ('EXT 3/4, SC HPF, SC LPF, AUDITION', '', 'Side-chain (§ 5) : HPF OFF à 2 kHz, LPF 500 Hz à OFF.'),
 ],
)
GATE['EN'] = dict(
 sub="Gate / expander from the 1982 series",
 cap="The RM1982Gate panel (rendered from the plug-in code, green colour, default settings, no signal).",
 S=[
  ('1. Overview', [
   "<b>RM1982Gate</b> is a noise gate and downward expander: it turns the signal down or off when it falls below a threshold. Use it to "
   "clean drum mics between hits, remove hiss from a take, or shorten a sound's tail. With a low ratio it becomes a gentle expander that "
   "simply deepens the quiet passages.",
   "IMAGE",
   "The display shows input level (grey), output (cyan) and reduction (amber), the <b>OPEN</b> and <b>CLOSE</b> thresholds as dashed lines "
   "and a small transfer curve. The <b>OPEN</b> LED below the threshold lights when the gate is open.",
   "<b>Latency</b>: zero, except with LOOKAHEAD (exactly its duration, compensated by REAPER).",
  ]),
  ('2. Installation', install_en('RM1982Gate') + [presets_en(PG)]),
  ('3. Controls', ['TABLE']),
  ('4. Threshold, CLOSE, ratio and range', [
   "BUL:The gate opens above <b>THRESHOLD</b> and closes below THRESHOLD minus <b>CLOSE</b> (−40 dBFS and 6 dB: closes at −46 dBFS). This gap "
   "stops the gate chattering around the threshold.",
   "BUL:<b>RATIO</b>: at 4:1, each dB below the threshold becomes 4 dB lower. Around 5:1 and above it gets close to a gate; <b>inf</b> = hard gate.",
   "BUL:<b>RANGE</b> sets the maximum reduction: 10 to 20 dB sounds more natural than a full cut.",
   "BUL:<b>MIX</b> blends the processed signal with the original: another way to keep some air.",
  ]),
  ('5. Side-chain', [
   "BUL:<b>SC HPF</b> and <b>SC LPF</b> filter the detection only: on a kick, a low SC LPF stops cymbals from opening the gate.",
   "BUL:<b>AUDITION</b> lets you hear the filtered detection signal.",
   "BUL:" + SC_EN.replace("EXT button", "EXT 3/4 button"),
  ]),
  ('6. Mouse and keyboard', None),
  ('7. Getting started', [
   "<b>1.</b> Start from a close preset. <b>2.</b> Set <b>THRESHOLD</b> so the OPEN LED lights on every hit, not on the background noise. "
   "<b>3.</b> Adjust <b>HOLD</b> and <b>RELEASE</b> to keep the natural tail. <b>4.</b> Dose with <b>RANGE</b>.",
   "BUL:<b>Drums</b>: RATIO inf, ATTACK 0.1 to 1 ms, HOLD 20 to 50 ms, RELEASE 80 to 200 ms, LOOKAHEAD 1 to 2 ms.",
   "BUL:<b>Vocals, guitar (hiss)</b>: RATIO 2:1 to 3:1, RANGE 6 to 12 dB, RELEASE 200 to 500 ms.",
   "To keep a mic's low end and only clean the highs, see <b>RM1982debleed</b>.",
  ]),
  ('8. FAQ', [
   "QA:The start of the hits is cut.|Shorten ATTACK or add 1 to 3 ms of LOOKAHEAD.",
   "QA:The gate clicks or chatters.|Increase CLOSE or HOLD, soften with KNEE.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('THRESHOLD', '−80 to 0 dBFS (def. −40)', 'Opening level.'),
  ('CLOSE', '0 to 24 dB (def. 3)', 'Hysteresis between opening and closing.'),
  ('RATIO', '1:1 to inf (def. 10:1)', 'Expansion below the threshold; inf = hard gate.'),
  ('RANGE', '0 to 100 dB (def. 40)', 'Maximum reduction.'),
  ('KNEE', '0 to 30 dB (def. 6)', 'Soft knee below the threshold.'),
  ('LOOKAHEAD', '0 to 10 ms (def. OFF)', 'Pre-opening (equal latency, compensated).'),
  ('ATTACK / HOLD / RELEASE', '0.01–250 ms / 0–250 ms / 5 ms–5 s', 'Opening, minimum open time, closing (def. 0.5 ms / 20 ms / 120 ms).'),
  ('MIX', '0 to 100 % (def. 100)', 'Dry (DRY) / processed (WET) blend.'),
  ('OUTPUT', '−20 to +20 dB (def. 0)', 'Output gain.'),
  ('EXT 3/4, SC HPF, SC LPF, AUDITION', '', 'Side-chain (§ 5): HPF OFF to 2 kHz, LPF 500 Hz to OFF.'),
 ],
)

# ================================================================ RM1982Transient
TR = dict(name='RM1982Transient', img='rm1982transient_face.png', version='1.9')
TR['FR'] = dict(
 sub="Modeleur de transitoires (transient designer) de la série 1982",
 cap="La façade de RM1982Transient (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RM1982Transient</b> change l'<b>attaque</b> et la <b>queue</b> (sustain) d'un son sans seuil à régler : il suit l'enveloppe du signal "
   "et agit pareil à fort et à faible niveau. Plus de claquement sur une caisse claire, moins de résonance sur un tom, une guitare "
   "acoustique plus percussive ou une room plus sèche : tout se fait avec deux potards.",
   "IMAGE",
   "L'écran <b>SHAPE</b> dessine la forme appliquée : le pic de départ (ATTACK et PUMP) puis la pente du sustain. Le gain de traitement est "
   "limité à +18 / −24 dB. Détection stéréo liée, <b>latence nulle</b>.",
  ]),
  ('2. Installation', install_fr('RM1982Transient') + [NOPRE_FR]),
  ('3. Réglages', ['TABLE']),
  ('4. SPEED et PUMP', [
   "<b>SPEED</b> fixe la durée considérée comme « attaque », de 1 à 50 ms (15 ms par défaut ; la majeure partie de la course est entre 1 et "
   "30 ms). À gauche, l'attaque est très courte et le sustain commence tôt ; à droite, l'attaque dure plus longtemps (utile sur une basse "
   "ou une guitare).",
   "<b>PUMP</b> creuse le son juste après l'attaque : l'attaque ressort par contraste, sans que le niveau crête monte. Il commence juste après "
   "l'attaque et sa durée suit SPEED.",
  ]),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "BUL:<b>Caisse claire, grosse caisse</b> : ATTACK +30 à +60 %, éventuellement PUMP 20 à 40 %, SPEED court (5 à 15 ms).",
   "BUL:<b>Toms, room trop résonants</b> : SUSTAIN −30 à −60 %.",
   "BUL:<b>Batterie plus « grosse »</b> : SUSTAIN +30 à +50 %, ATTACK légèrement négatif.",
   "BUL:<b>Guitare acoustique</b> : ATTACK +20 à +40 %, SPEED 15 à 25 ms.",
   "En montant l'attaque, gardez <b>CLIP 0 dB</b> allumé ou baissez OUTPUT : les crêtes montent.",
  ]),
  ('7. Questions fréquentes', [
   "QA:À quoi sert SIDECHAIN ?|La détection vient des entrées 3/4 et l'effet s'applique au signal principal : par exemple façonner une basse "
   "au rythme de la grosse caisse. " + SC_FR.split(' : ', 1)[1].replace("le bouton EXT", "le bouton SIDECHAIN"),
   "QA:Que fait VINTAGE ?|Des filtres très doux (3 dB/oct) : coupe-bas à 50 Hz et coupe-haut à 10 kHz, comme sur le RM1982.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('ATTACK', '−100 à +100 % (déf. 0)', 'Renforce ou atténue l\'attaque (le transitoire).'),
  ('PUMP', '0 à 100 % (déf. 0)', 'Creux juste après l\'attaque (§ 4).'),
  ('SUSTAIN', '−100 à +100 % (déf. 0)', 'Renforce ou atténue la queue du son.'),
  ('SPEED', '1 à 50 ms (déf. 15)', 'Durée de la fenêtre d\'attaque (§ 4).'),
  ('OUTPUT', '−20 à +20 dB (déf. 0)', 'Gain de sortie.'),
  ('SIDECHAIN', 'on / off', 'Détection sur les entrées 3/4.'),
  ('VINTAGE', 'on / off', 'Filtres doux 50 Hz / 10 kHz.'),
  ('CLIP 0 dB', 'on / off (déf. on)', 'Écrêtage de sécurité à 0 dBFS, désactivable.'),
 ],
)
TR['EN'] = dict(
 sub="Transient designer from the 1982 series",
 cap="The RM1982Transient panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RM1982Transient</b> changes the <b>attack</b> and the <b>tail</b> (sustain) of a sound with no threshold to set: it follows the "
   "signal envelope and acts the same at high and low level. More snap on a snare, less ring on a tom, a more percussive acoustic guitar "
   "or a drier room: it all happens with two knobs.",
   "IMAGE",
   "The <b>SHAPE</b> display draws the applied shape: the starting peak (ATTACK and PUMP) then the sustain slope. Processing gain is "
   "limited to +18 / −24 dB. Linked stereo detection, <b>zero latency</b>.",
  ]),
  ('2. Installation', install_en('RM1982Transient') + [NOPRE_EN]),
  ('3. Controls', ['TABLE']),
  ('4. SPEED and PUMP', [
   "<b>SPEED</b> sets how long counts as \"attack\", from 1 to 50 ms (15 ms by default; most of the travel is between 1 and 30 ms). To the "
   "left, the attack is very short and the sustain starts early; to the right, the attack lasts longer (useful on bass or guitar).",
   "<b>PUMP</b> scoops the sound right after the attack: the attack stands out by contrast, without raising the peak level. It starts right "
   "after the attack and its length follows SPEED.",
  ]),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "BUL:<b>Snare, kick</b>: ATTACK +30 to +60 %, maybe PUMP 20 to 40 %, short SPEED (5 to 15 ms).",
   "BUL:<b>Ringing toms, room</b>: SUSTAIN −30 to −60 %.",
   "BUL:<b>Bigger drums</b>: SUSTAIN +30 to +50 %, ATTACK slightly negative.",
   "BUL:<b>Acoustic guitar</b>: ATTACK +20 to +40 %, SPEED 15 to 25 ms.",
   "When raising the attack, keep <b>CLIP 0 dB</b> on or lower OUTPUT: peaks go up.",
  ]),
  ('7. FAQ', [
   "QA:What is SIDECHAIN for?|Detection comes from inputs 3/4 and the effect applies to the main signal: for example shaping a bass in time "
   "with the kick. " + SC_EN.split(': ', 1)[1].replace("EXT button", "SIDECHAIN button"),
   "QA:What does VINTAGE do?|Very gentle filters (3 dB/oct): low cut at 50 Hz and high cut at 10 kHz, as on the RM1982.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('ATTACK', '−100 to +100 % (def. 0)', 'Boosts or reduces the attack (the transient).'),
  ('PUMP', '0 to 100 % (def. 0)', 'Dip right after the attack (§ 4).'),
  ('SUSTAIN', '−100 to +100 % (def. 0)', 'Boosts or reduces the tail of the sound.'),
  ('SPEED', '1 to 50 ms (def. 15)', 'Length of the attack window (§ 4).'),
  ('OUTPUT', '−20 to +20 dB (def. 0)', 'Output gain.'),
  ('SIDECHAIN', 'on / off', 'Detection on inputs 3/4.'),
  ('VINTAGE', 'on / off', 'Gentle 50 Hz / 10 kHz filters.'),
  ('CLIP 0 dB', 'on / off (def. on)', 'Safety clipping at 0 dBFS, can be turned off.'),
 ],
)

# ================================================================ RM1982dynawindow
DW = dict(name='RM1982dynawindow', img='rm1982dynawindow_face.png', version='1.6')
DW['FR'] = dict(
 sub="Compresseur / expandeur à fenêtre dynamique (création ReNo Mellow)",
 cap="La façade de RM1982dynawindow (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RM1982dynawindow</b> est une idée originale ReNo Mellow : autour du seuil, une <b>fenêtre</b> où le signal reste intact ; au-dessus, il "
   "est <b>compressé</b> ; en dessous, il est <b>expansé</b>. Le résultat : une dynamique naturelle au cœur du jeu, les crêtes tenues et le "
   "bruit de fond ou la repisse abaissés, avec un seul seuil à régler.",
   "IMAGE",
   "La courbe de transfert montre la fenêtre (zone centrale), la pente de compression au-dessus et celle d'expansion en dessous. Le vumètre "
   "affiche la variation de gain ; les LED <b>COMP</b>, <b>WINDOW</b> et <b>EXP</b> indiquent la zone dans laquelle se trouve le signal.",
   "<b>Détection</b> : RMS, en anticipation (feedforward), stéréo liée (le canal le plus fort commande). Petit genou de 2 dB à chaque bord "
   "de la fenêtre ; expansion plafonnée à 40 dB. Latence nulle.",
  ]),
  ('2. Installation', install_fr('RM1982dynawindow') + [NOPRE_FR]),
  ('3. Réglages', ['TABLE']),
  ('4. Les temps', [
   "BUL:<b>COMP ATTACK</b> : FAST 1 ms ou SLOW 30 ms. Le relâchement de la compression est <b>automatique</b>, à la manière d'une cellule "
   "optique (comme RM2A) : la moitié revient en environ 100 ms, le reste en 0,8 à 5 s selon la durée de la compression passée.",
   "BUL:<b>EXP ATTACK</b> (ouverture) : FAST 1 ms ou SLOW 15 ms. <b>EXP RELEASE</b> (fermeture) : FAST 100 ms, MED 300 ms ou SLOW 600 ms.",
   "Le rappel des temps choisis s'affiche en bas à droite de la façade.",
  ]),
  ('5. Souris et clavier', None),
  ('6. Bien démarrer', [
   "<b>1.</b> Réglez <b>THRESHOLD</b> sur le niveau moyen du jeu (le vumètre reste vers 0 et la LED WINDOW s'allume la plupart du temps). "
   "<b>2.</b> Élargissez ou rétrécissez la fenêtre avec <b>WINDOW</b>. <b>3.</b> Choisissez les ratios : 2:1 et 1:2 pour un effet discret, "
   "20:1 et 1:8 pour tenir fermement les crêtes et nettoyer les silences.",
   "BUL:<b>Voix</b> : WINDOW ±6 à ±9 dB, COMP 4:1 SLOW, EXP 1:2 avec EXP RELEASE MED : la voix est tenue et la respiration abaissée.",
   "BUL:<b>Batterie</b> : WINDOW ±9 à ±12 dB, COMP 2:1, EXP 1:4 FAST : plus de punch, moins de repisse.",
   "BUL:<b>Basse</b> : SC FILTER vers 80 à 100 Hz pour que les notes graves ne dominent pas la détection.",
  ]),
  ('7. Questions fréquentes', [
   "QA:Quel niveau régler pour le seuil ?|Le seuil est en dBFS RMS ; sa valeur en dBu est rappelée dessous (0 VU = +4 dBu = −18 dBFS).",
   "QA:EXT SC et VINTAGE ?|EXT SC prend la détection sur les entrées 3/4. VINTAGE ajoute en sortie un coupe-bas à 100 Hz et un coupe-haut à "
   "10 kHz très doux (3 dB/oct), avec +2 dB de compensation. Un écrêteur de sécurité invisible coupe à 0 dBFS.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('THRESHOLD', '−60 à 0 dBFS RMS (déf. −24)', 'Centre de la fenêtre.'),
  ('WINDOW', '±3 à ±18 dB (déf. ±9)', 'Largeur de la zone intacte autour du seuil.'),
  ('SC FILTER', 'OFF, 20 à 300 Hz', 'Coupe-bas 12 dB/oct sur la détection seulement.'),
  ('OUTPUT', '−20 à +20 dB (déf. 0)', 'Gain de sortie.'),
  ('EXT SC / VINTAGE', 'on / off', 'Détection sur les entrées 3/4 / filtres de sortie doux.'),
  ('COMP RATIO', '2:1 / 4:1 / 20:1', 'Compression au-dessus de la fenêtre.'),
  ('COMP ATTACK', 'FAST / SLOW', '1 ms ou 30 ms ; relâchement automatique (§ 4).'),
  ('EXP RATIO', '1:2 / 1:4 / 1:8', 'Expansion sous la fenêtre.'),
  ('EXP ATTACK / RELEASE', 'FAST / SLOW ; FAST / MED / SLOW', 'Ouverture 1 ou 15 ms ; fermeture 100, 300 ou 600 ms.'),
 ],
)
DW['EN'] = dict(
 sub="Dynamic window compressor / expander (a ReNo Mellow design)",
 cap="The RM1982dynawindow panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RM1982dynawindow</b> is an original ReNo Mellow idea: around the threshold, a <b>window</b> where the signal stays untouched; above it, "
   "the signal is <b>compressed</b>; below it, it is <b>expanded</b>. The result: natural dynamics at the heart of the performance, peaks "
   "held and background noise or bleed lowered, with a single threshold to set.",
   "IMAGE",
   "The transfer curve shows the window (centre zone), the compression slope above and the expansion slope below. The VU meter shows the gain "
   "change; the <b>COMP</b>, <b>WINDOW</b> and <b>EXP</b> LEDs show which zone the signal is in.",
   "<b>Detection</b>: RMS, feedforward, linked stereo (the louder channel drives). Small 2 dB knee at each edge of the window; expansion "
   "capped at 40 dB. Zero latency.",
  ]),
  ('2. Installation', install_en('RM1982dynawindow') + [NOPRE_EN]),
  ('3. Controls', ['TABLE']),
  ('4. Timing', [
   "BUL:<b>COMP ATTACK</b>: FAST 1 ms or SLOW 30 ms. Compression release is <b>automatic</b>, like an optical cell (as in RM2A): half comes "
   "back in about 100 ms, the rest in 0.8 to 5 s depending on how long the compression lasted.",
   "BUL:<b>EXP ATTACK</b> (opening): FAST 1 ms or SLOW 15 ms. <b>EXP RELEASE</b> (closing): FAST 100 ms, MED 300 ms or SLOW 600 ms.",
   "A reminder of the chosen times is shown at the bottom right of the panel.",
  ]),
  ('5. Mouse and keyboard', None),
  ('6. Getting started', [
   "<b>1.</b> Set <b>THRESHOLD</b> to the average playing level (the meter stays around 0 and the WINDOW LED is lit most of the time). "
   "<b>2.</b> Widen or narrow the window with <b>WINDOW</b>. <b>3.</b> Choose the ratios: 2:1 and 1:2 for a subtle effect, 20:1 and 1:8 to "
   "hold peaks firmly and clean the silences.",
   "BUL:<b>Vocals</b>: WINDOW ±6 to ±9 dB, COMP 4:1 SLOW, EXP 1:2 with EXP RELEASE MED: the voice is held and breaths lowered.",
   "BUL:<b>Drums</b>: WINDOW ±9 to ±12 dB, COMP 2:1, EXP 1:4 FAST: more punch, less bleed.",
   "BUL:<b>Bass</b>: SC FILTER around 80 to 100 Hz so low notes do not dominate the detection.",
  ]),
  ('7. FAQ', [
   "QA:What level for the threshold?|The threshold is in dBFS RMS; its dBu value is shown below it (0 VU = +4 dBu = −18 dBFS).",
   "QA:EXT SC and VINTAGE?|EXT SC takes detection from inputs 3/4. VINTAGE adds a very gentle (3 dB/oct) 100 Hz low cut and 10 kHz high cut "
   "at the output, with +2 dB of make-up. An invisible safety clipper cuts at 0 dBFS.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('THRESHOLD', '−60 to 0 dBFS RMS (def. −24)', 'Centre of the window.'),
  ('WINDOW', '±3 to ±18 dB (def. ±9)', 'Width of the untouched zone around the threshold.'),
  ('SC FILTER', 'OFF, 20 to 300 Hz', '12 dB/oct low cut on the detection only.'),
  ('OUTPUT', '−20 to +20 dB (def. 0)', 'Output gain.'),
  ('EXT SC / VINTAGE', 'on / off', 'Detection on inputs 3/4 / gentle output filters.'),
  ('COMP RATIO', '2:1 / 4:1 / 20:1', 'Compression above the window.'),
  ('COMP ATTACK', 'FAST / SLOW', '1 ms or 30 ms; automatic release (§ 4).'),
  ('EXP RATIO', '1:2 / 1:4 / 1:8', 'Expansion below the window.'),
  ('EXP ATTACK / RELEASE', 'FAST / SLOW; FAST / MED / SLOW', 'Opening 1 or 15 ms; closing 100, 300 or 600 ms.'),
 ],
)

# ================================================================ RM33609
N33 = dict(name='RM33609', img='rm33609_face.png', version='1.6')
N33['FR'] = dict(
 sub="Limiteur / compresseur stéréo à pont de diodes inspiré du Neve 33609",
 cap="La façade de RM33609 (rendu par le code du plug-in, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RM33609</b> s'inspire du 33609, le limiteur / compresseur stéréo à pont de diodes des consoles britanniques, célèbre sur les bus "
   "de mix et de batterie. Chaque canal a deux sections : un <b>limiteur</b> pour tenir les crêtes et un <b>compresseur</b> à courbe très "
   "douce, avec leurs réglages de seuil, de recovery (relâchement) et d'attaque. La couleur des transfos et de l'ampli classe A est "
   "présente dès que le canal est en service.",
   "IMAGE",
   "<b>Fonctionnement</b> : le compresseur détecte après le pont de diodes (contre-réaction) et sa courbe est progressive : le vrai ratio n'est "
   "atteint qu'environ 5 dB au-dessus du seuil. Le limiteur détecte en sortie, après le gain de make-up. Le pont prend toujours la plus "
   "forte des deux commandes. La distorsion (surtout harmonique 3) monte avec la réduction, comme sur l'appareil.",
   "<b>Chaîne du signal</b> : entrée → CALIB → transfo d'entrée (ANALOG) → pont de diodes → ampli classe A (gain) → transfo de sortie → "
   "compensation du CALIB → écrêteur 0 dBFS. Latence : zéro.",
  ]),
  ('2. Installation', install_fr('RM33609') + [presets_fr("<b>Start Here</b>")]),
  ('3. Calibration', cal('FR', 'RM33609', "Les seuils sont gradués en <b>dBu</b> comme sur la machine : un seuil de +4 dBu correspond à un "
                         "signal de −18 dBFS RMS. Le seuil du limiteur se lit en sortie.")),
  ('4. Réglages (par canal)', ['TABLE']),
  ('5. Commutateurs communs', [
   "BUL:<b>stereo / mono</b> : en <b>stereo</b>, les deux canaux sont liés : leurs commandes de gain sont reliées (même réduction) et "
   "tourner un réglage d'un canal change aussi l'autre. En <b>mono</b>, les deux canaux sont indépendants (deux sources différentes).",
   "BUL:<b>bypass / in</b> (par canal) : en bypass, le signal passe directement, sans traitement et sans couleur, comme sur l'original.",
   "BUL:<b>ANALOG</b> : légère saturation de l'étage d'entrée. <b>CALIB</b> : trim d'entrée compensé en sortie (§ 3).",
  ]),
  ('6. Souris et clavier', None),
  ('7. Bien démarrer', [
   "<b>1.</b> Partez du preset <b>Start Here</b>, en stereo sur un bus. <b>2.</b> Compresseur en service (<b>compress in</b>), ratio 2:1 ou "
   "3:1, recovery <b>a1</b> ou <b>a2</b> (automatique). <b>3.</b> Baissez le seuil du compresseur jusqu'à 2 à 4 dB de réduction. "
   "<b>4.</b> Compensez avec <b>gain</b>. <b>5.</b> Si besoin, mettez le limiteur en service avec un seuil haut pour attraper seulement les crêtes.",
   "BUL:<b>Bus batterie</b> : ratio 4:1 à 6:1, attaque fast, recovery 100 à 400 ms, beaucoup de réduction pour un son dense.",
   "BUL:<b>Bus de mix</b> : ratio 1.5:1 ou 2:1, attaque slow, recovery a2, 1 à 2 dB.",
  ]),
  ('8. Questions fréquentes', [
   "QA:Que sont a1 et a2 ?|Des recovery automatiques à deux vitesses : a1 relâche en 100 ms après un pic court et en 2 s après une "
   "compression longue ; a2 en 50 ms et 5 s. Les crêtes relâchent vite, le niveau général reste tenu.",
   "QA:Le gain ne change rien.|Comme sur l'original, le gain de make-up n'agit que quand le compresseur est en service (compress in).",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('LIMIT threshold', '+4 à +15 dBu (déf. +8)', 'Seuil du limiteur, en sortie, par pas de 1 dB.'),
  ('LIMIT recovery', '50 / 100 / 200 / 800 ms, a1, a2', 'Relâchement du limiteur (déf. 200 ms).'),
  ('LIMIT attack', 'fast / slow', '2 ms ou 4 ms.'),
  ('limit in', 'on / off (déf. off)', 'Met le limiteur en service.'),
  ('COMPRESS threshold', '−20 à +10 dBu (déf. −4)', 'Seuil du compresseur, par pas de 2 dB.'),
  ('COMPRESS recovery', '100 / 400 / 800 / 1500 ms, a1, a2', 'Relâchement du compresseur (déf. 400 ms).'),
  ('gain', '0 à 20 dB (déf. 0)', 'Gain de make-up, par pas de 2 dB (compresseur en service seulement).'),
  ('ratio', '1.5 / 2 / 3 / 4 / 6:1 (déf. 2:1)', 'Ratio du compresseur.'),
  ('COMPRESS attack', 'fast / slow', '3 ms ou 6 ms, avec coupe-bas à 100 Hz dans la détection.'),
  ('compress in', 'on / off (déf. on)', 'Met le compresseur en service.'),
 ],
)
N33['EN'] = dict(
 sub="Diode-bridge stereo limiter / compressor inspired by the Neve 33609",
 cap="The RM33609 panel (rendered from the plug-in code, default settings).",
 S=[
  ('1. Overview', [
   "<b>RM33609</b> is inspired by the 33609, the diode-bridge stereo limiter / compressor from British consoles, famous on mix and drum buses. "
   "Each channel has two sections: a <b>limiter</b> to hold peaks and a very soft-curve <b>compressor</b>, each with threshold, recovery "
   "(release) and attack controls. The colour of the transformers and the class A amplifier is present as soon as the channel is in.",
   "IMAGE",
   "<b>How it works</b>: the compressor detects after the diode bridge (feedback) and its curve is gradual: the true ratio is only reached "
   "about 5 dB above the threshold. The limiter detects at the output, after make-up gain. The bridge always takes the stronger of the two "
   "controls. Distortion (mostly 3rd harmonic) rises with the reduction, as on the unit.",
   "<b>Signal flow</b>: input → CALIB → input transformer (ANALOG) → diode bridge → class A amp (gain) → output transformer → CALIB "
   "compensation → 0 dBFS clipper. Latency: zero.",
  ]),
  ('2. Installation', install_en('RM33609') + [presets_en("<b>Start Here</b>")]),
  ('3. Calibration', cal('EN', 'RM33609', "Thresholds are scaled in <b>dBu</b> like the unit: a +4 dBu threshold matches a −18 dBFS RMS "
                         "signal. The limiter threshold is read at the output.")),
  ('4. Controls (per channel)', ['TABLE']),
  ('5. Common switches', [
   "BUL:<b>stereo / mono</b>: in <b>stereo</b>, both channels are linked: their gain controls are tied (same reduction) and turning a control "
   "on one channel also changes the other. In <b>mono</b>, the two channels are independent (two different sources).",
   "BUL:<b>bypass / in</b> (per channel): in bypass, the signal goes straight through, with no processing and no colour, as on the original.",
   "BUL:<b>ANALOG</b>: slight input-stage saturation. <b>CALIB</b>: input trim compensated at the output (§ 3).",
  ]),
  ('6. Mouse and keyboard', None),
  ('7. Getting started', [
   "<b>1.</b> Start from the <b>Start Here</b> preset, in stereo on a bus. <b>2.</b> Compressor in (<b>compress in</b>), ratio 2:1 or 3:1, "
   "recovery <b>a1</b> or <b>a2</b> (automatic). <b>3.</b> Lower the compressor threshold to 2 to 4 dB of reduction. <b>4.</b> Make up with "
   "<b>gain</b>. <b>5.</b> If needed, put the limiter in with a high threshold to catch only the peaks.",
   "BUL:<b>Drum bus</b>: ratio 4:1 to 6:1, fast attack, recovery 100 to 400 ms, lots of reduction for a dense sound.",
   "BUL:<b>Mix bus</b>: ratio 1.5:1 or 2:1, slow attack, recovery a2, 1 to 2 dB.",
  ]),
  ('8. FAQ', [
   "QA:What are a1 and a2?|Two-speed automatic recoveries: a1 releases in 100 ms after a short peak and in 2 s after long compression; a2 in "
   "50 ms and 5 s. Peaks release fast, the overall level stays held.",
   "QA:Gain does nothing.|As on the original, make-up gain only acts when the compressor is in (compress in).",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('LIMIT threshold', '+4 to +15 dBu (def. +8)', 'Limiter threshold, at the output, in 1 dB steps.'),
  ('LIMIT recovery', '50 / 100 / 200 / 800 ms, a1, a2', 'Limiter release (def. 200 ms).'),
  ('LIMIT attack', 'fast / slow', '2 ms or 4 ms.'),
  ('limit in', 'on / off (def. off)', 'Puts the limiter in.'),
  ('COMPRESS threshold', '−20 to +10 dBu (def. −4)', 'Compressor threshold, in 2 dB steps.'),
  ('COMPRESS recovery', '100 / 400 / 800 / 1500 ms, a1, a2', 'Compressor release (def. 400 ms).'),
  ('gain', '0 to 20 dB (def. 0)', 'Make-up gain, in 2 dB steps (compressor in only).'),
  ('ratio', '1.5 / 2 / 3 / 4 / 6:1 (def. 2:1)', 'Compressor ratio.'),
  ('COMPRESS attack', 'fast / slow', '3 ms or 6 ms, with a 100 Hz low cut in the detection.'),
  ('compress in', 'on / off (def. on)', 'Puts the compressor in.'),
 ],
)

# ================================================================ RM9000JDYN
J9 = dict(name='RM9000JDYN', img='rm9000jdyn_face.png', version='1.6')
J9['FR'] = dict(
 sub="Dynamiques de tranche inspirées de la SSL 9000J",
 cap="La façade de RM9000JDYN (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RM9000JDYN</b> reprend la section dynamique d'une tranche de console SSL 9000J : un <b>compresseur / limiteur</b> VCA (en haut, potards "
   "gris) et une <b>porte / expandeur</b> (en bas, potards verts), qui partagent la même VCA. C'est l'outil rapide et précis du mixage sur "
   "console : voix, basse, batterie, tout passe par là.",
   "IMAGE",
   "<b>Compresseur</b> : en anticipation (feedforward), ratio continu de 1:1 (inactif) à inf (limiteur). En mode normal, détection RMS avec "
   "genou doux et attaque qui dépend du programme (environ 18 ms pour 10 dB, 3 ms pour 30 dB). <b>Le make-up est automatique</b> : en "
   "baissant le seuil, la sortie remonte d'autant, donc le niveau reste à peu près constant (la compensation est affichée sous THRESH).",
   "<b>Porte / expandeur</b> : porte par défaut, expandeur 2:1 avec EXP. Le seuil de fermeture est plus bas que celui d'ouverture "
   "(hystérésis de 2 dB à +10, 10 dB à −30). RANGE à 0 = section inactive.",
  ]),
  ('2. Installation', install_fr('RM9000JDYN') + [NOPRE_FR]),
  ('3. Calibration', cal('FR', 'RM9000JDYN', "Les seuils sont gradués par rapport à 0 VU : THRESH 0 dB = sinusoïde à −18 dBFS RMS. Les LED "
                         "<b>INPUT</b> (+6, +3, 0, −6, −12) montrent le niveau d'entrée après CALIB : visez la LED 0 sur les passages forts.")),
  ('4. Réglages', ['TABLE']),
  ('5. Bypass, LINK et vumètres', [
   "BUL:<b>IN</b> (au centre) met toute la section en service. <b>COMP</b> et <b>GATE / EXP</b> se contournent séparément ; les détecteurs "
   "continuent de tourner, donc la commutation se fait sans saut.",
   "BUL:<b>LINK</b> relie les deux canaux : la plus forte réduction s'applique aux deux, et la porte s'ouvre si l'un des deux dépasse le seuil.",
   "BUL:<b>GR</b> : deux colonnes de LED, réduction du compresseur et de la porte (3 à 20 dB).",
  ]),
  ('6. Souris et clavier', None),
  ('7. Bien démarrer', [
   "<b>1.</b> Réglez CALIB pour que la LED INPUT 0 s'allume sur les passages forts. <b>2.</b> Compresseur : RATIO 3:1 à 4:1, baissez THRESH "
   "jusqu'à 3 à 6 dB sur les LED GR ; le niveau reste stable grâce au make-up automatique. <b>3.</b> Porte : montez RANGE, réglez son "
   "THRESH, puis HOLD et RELEASE.",
   "BUL:<b>Voix</b> : RATIO 3:1, RELEASE 0,2 à 0,4 s ; expandeur (EXP) avec RANGE 6 à 10 dB pour baisser la repisse entre les phrases.",
   "BUL:<b>Caisse claire</b> : FAST ATTK et PK pour attraper les coups, porte avec FAST ATTK, HOLD 20 à 50 ms.",
   "BUL:<b>Limiteur</b> : RATIO à fond (inf) et PK.",
  ]),
  ('8. Questions fréquentes', [
   "QA:Que change PK ?|Détection crête avec genou dur : la compression réagit à chaque transitoire et le ratio « tire » plus. Sans PK, "
   "détection RMS « over-easy », plus douce.",
   "QA:OUT et ANALOG ?|OUT est un gain de sortie après le traitement (−12 à +12 dB). ANALOG ajoute une légère saturation d'entrée.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('RATIO', '1:1 à inf (déf. 2,6:1)', 'Ratio du compresseur ; 1:1 = inactif, inf = limiteur.'),
  ('THRESH (comp.)', '+10 à −20 dB (déf. 0)', 'Seuil du compresseur, par rapport à 0 VU ; make-up automatique.'),
  ('RELEASE (comp.)', '0,1 à 4 s (déf. 0,3)', 'Relâchement du compresseur.'),
  ('PK', 'on / off', 'Détection crête, genou dur.'),
  ('FAST ATTK (comp.)', 'on / off', 'Attaque rapide : 3 ms pour 20 dB.'),
  ('RANGE', '0 à 40 dB (déf. OFF)', 'Profondeur de la porte / expandeur ; 0 = inactif.'),
  ('THRESH (porte)', '−30 à +10 dB (déf. −20)', 'Seuil d\'ouverture.'),
  ('RELEASE (porte)', '0,1 à 4 s (déf. 0,3)', 'Fermeture.'),
  ('HOLD', '0 à 300 ms (déf. 0)', 'Durée minimale d\'ouverture.'),
  ('EXP', 'on / off', 'Expandeur 2:1 au lieu de la porte.'),
  ('FAST ATTK (porte)', 'on / off', 'Ouverture en 100 µs au lieu de 1,5 ms.'),
  ('IN, COMP, GATE / EXP, LINK', 'on / off', 'Bypass et liaison (§ 5).'),
  ('ANALOG, CALIB, OUT', '— / ±12 dB / ±12 dB', 'Saturation d\'entrée, trim compensé (§ 3), gain de sortie.'),
 ],
)
J9['EN'] = dict(
 sub="Channel dynamics inspired by the SSL 9000J",
 cap="The RM9000JDYN panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RM9000JDYN</b> recreates the dynamics section of an SSL 9000J console channel: a VCA <b>compressor / limiter</b> (top, grey knobs) and "
   "a <b>gate / expander</b> (bottom, green knobs) sharing the same VCA. It is the fast, precise tool of console mixing: vocals, bass, drums, "
   "everything goes through it.",
   "IMAGE",
   "<b>Compressor</b>: feedforward, continuous ratio from 1:1 (inactive) to inf (limiter). In normal mode, RMS detection with a soft knee "
   "and programme-dependent attack (about 18 ms for 10 dB, 3 ms for 30 dB). <b>Make-up is automatic</b>: as you lower the threshold, the "
   "output comes up by the same amount, so the level stays roughly constant (the make-up is shown below THRESH).",
   "<b>Gate / expander</b>: gate by default, 2:1 expander with EXP. The closing threshold is lower than the opening one (hysteresis of 2 dB at "
   "+10, 10 dB at −30). RANGE at 0 = section inactive.",
  ]),
  ('2. Installation', install_en('RM9000JDYN') + [NOPRE_EN]),
  ('3. Calibration', cal('EN', 'RM9000JDYN', "Thresholds are scaled relative to 0 VU: THRESH 0 dB = a sine at −18 dBFS RMS. The <b>INPUT</b> "
                         "LEDs (+6, +3, 0, −6, −12) show the input level after CALIB: aim for the 0 LED on loud passages.")),
  ('4. Controls', ['TABLE']),
  ('5. Bypass, LINK and meters', [
   "BUL:<b>IN</b> (centre) puts the whole section in. <b>COMP</b> and <b>GATE / EXP</b> are bypassed separately; the detectors keep running, "
   "so switching is seamless.",
   "BUL:<b>LINK</b> ties both channels: the stronger reduction applies to both, and the gate opens if either channel goes above the threshold.",
   "BUL:<b>GR</b>: two LED columns, compressor and gate reduction (3 to 20 dB).",
  ]),
  ('6. Mouse and keyboard', None),
  ('7. Getting started', [
   "<b>1.</b> Set CALIB so the INPUT 0 LED lights on loud passages. <b>2.</b> Compressor: RATIO 3:1 to 4:1, lower THRESH to 3 to 6 dB on the "
   "GR LEDs; the level stays steady thanks to automatic make-up. <b>3.</b> Gate: raise RANGE, set its THRESH, then HOLD and RELEASE.",
   "BUL:<b>Vocals</b>: RATIO 3:1, RELEASE 0.2 to 0.4 s; expander (EXP) with RANGE 6 to 10 dB to lower bleed between phrases.",
   "BUL:<b>Snare</b>: FAST ATTK and PK to catch the hits, gate with FAST ATTK, HOLD 20 to 50 ms.",
   "BUL:<b>Limiter</b>: RATIO fully up (inf) and PK.",
  ]),
  ('8. FAQ', [
   "QA:What does PK change?|Peak detection with a hard knee: compression reacts to every transient and the ratio \"pulls\" more. Without PK, "
   "\"over-easy\" RMS detection, softer.",
   "QA:OUT and ANALOG?|OUT is an output gain after processing (−12 to +12 dB). ANALOG adds slight input saturation.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('RATIO', '1:1 to inf (def. 2.6:1)', 'Compressor ratio; 1:1 = inactive, inf = limiter.'),
  ('THRESH (comp.)', '+10 to −20 dB (def. 0)', 'Compressor threshold, relative to 0 VU; automatic make-up.'),
  ('RELEASE (comp.)', '0.1 to 4 s (def. 0.3)', 'Compressor release.'),
  ('PK', 'on / off', 'Peak detection, hard knee.'),
  ('FAST ATTK (comp.)', 'on / off', 'Fast attack: 3 ms for 20 dB.'),
  ('RANGE', '0 to 40 dB (def. OFF)', 'Gate / expander depth; 0 = inactive.'),
  ('THRESH (gate)', '−30 to +10 dB (def. −20)', 'Opening threshold.'),
  ('RELEASE (gate)', '0.1 to 4 s (def. 0.3)', 'Closing.'),
  ('HOLD', '0 to 300 ms (def. 0)', 'Minimum open time.'),
  ('EXP', 'on / off', '2:1 expander instead of the gate.'),
  ('FAST ATTK (gate)', 'on / off', 'Opens in 100 µs instead of 1.5 ms.'),
  ('IN, COMP, GATE / EXP, LINK', 'on / off', 'Bypass and link (§ 5).'),
  ('ANALOG, CALIB, OUT', '— / ±12 dB / ±12 dB', 'Input saturation, compensated trim (§ 3), output gain.'),
 ],
)

# ================================================================ RMEL8
PEL = "<b>Drums Buss</b>, <b>Bass Opto</b>, <b>Snare Grabber</b>, <b>Kick Pop Classic</b>, <b>Anything sound better</b>"
EL8 = dict(name='RMEL8', img='rmel8_face.png', version='1.6')
EL8['FR'] = dict(
 sub="Compresseur de caractère inspiré du Distressor",
 cap="La façade de RMEL8 (rendu par le code du plug-in, couleur verte, réglages par défaut).",
 S=[
  ('1. Présentation', [
   "<b>RMEL8</b> s'inspire du Distressor d'Empirical Labs, le compresseur « couteau suisse » des studios : du nivellement doux en 2:1 à "
   "l'écrasement total en NUKE, avec des circuits de distorsion harmonique qui ajoutent du grain. Il convient à tout : batterie, basse, "
   "voix, guitares, room.",
   "IMAGE",
   "La compression se règle avec <b>INPUT</b> (plus haut = plus de compression) et se compense avec <b>OUTPUT</b> : 5 = gain unitaire, 4 dB "
   "par graduation. Chaque ratio a son propre seuil et son propre genou. Les LED du haut affichent la réduction de gain (1 à 26 dB) ; "
   "<b>1% THD</b> et <b>REDLINE</b> (3 % ou écrêtage de sortie) signalent la distorsion.",
   "<b>Chaîne du signal</b> : entrée → CALIB → INPUT (ANALOG) → (coupe-bas AUDIO HP) → VCA (RATIO, ATTACK, RELEASE, détecteur DETECT) → "
   "distorsion DIST 2 / DIST 3 → OUTPUT → MIX → SMOOTH → compensation du CALIB → écrêteur 0 dBFS. Latence : zéro.",
  ]),
  ('2. Installation', install_fr('RMEL8') + [presets_fr(PEL)]),
  ('3. Calibration', cal('FR', 'RMEL8', "Repère : ratio <b>6:1</b> et <b>INPUT à 5</b>, une sinusoïde à 0 VU (−18 dBFS RMS) tombe au centre du "
                         "genou (1 dB de réduction). <b>INPUT et OUTPUT à 5</b> = gain unitaire.")),
  ('4. Réglages', ['TABLE']),
  ('5. Les ratios', ['TABLE5']),
  ('6. DETECT, AUDIO et SMOOTH', [
   "BUL:Le bouton <b>DETECT</b> fait défiler les options du détecteur (LED à côté) : <b>HP</b> (coupe-bas 100 Hz : la basse fait moins pomper), "
   "<b>BAND</b> (accent +9 dB à 6 kHz : réagit plus aux aigus, effet de de-esser), <b>LINK</b> (liaison stéréo).",
   "BUL:Le bouton <b>AUDIO</b> fait défiler : <b>HP</b> (coupe-bas 18 dB/oct sur le son, −3 dB à 60 Hz), <b>DIST 2</b> (harmonique 2, chaude, "
   "surtout en compression et avec un relâchement rapide), <b>DIST 3</b> (harmonique 3, plus agressive).",
   "BUL:<b>SMOOTH</b> : filtres doux en sortie (coupe-bas sous 100 Hz, coupe-haut dès 5 kHz, 3 dB/oct) pour un son plus rond.",
   "On peut aussi cliquer directement sur un ratio ou sur une LED de mode.",
  ]),
  ('7. Souris et clavier', None),
  ('8. Bien démarrer', [
   "<b>1.</b> Choisissez un ratio. <b>2.</b> Montez <b>INPUT</b> jusqu'à la réduction voulue sur les LED. <b>3.</b> Réglez ATTACK et RELEASE "
   "(<b>0 = le plus rapide</b>, 10 = le plus lent). <b>4.</b> Compensez avec <b>OUTPUT</b> en comparant avec BYPASS.",
   "BUL:<b>Voix</b> : 3:1 ou 4:1, ATTACK 5 à 7, RELEASE 3 à 5, DETECT BAND si les « s » ressortent.",
   "BUL:<b>Basse</b> : 10:1 Opto, ATTACK 5, RELEASE 5 à 7 (preset Bass Opto).",
   "BUL:<b>Room de batterie</b> : NUKE, ATTACK et RELEASE rapides, DIST 2, puis MIX 30 à 50 %.",
   "BUL:<b>Couleur seule</b> : ratio 1:1, DIST 2 ou DIST 3 : pas de compression, seulement les circuits de chaleur.",
  ]),
  ('9. Questions fréquentes', [
   "QA:La LED REDLINE s'allume.|La distorsion dépasse 3 % ou la sortie écrête : baissez OUTPUT ou INPUT, sauf si c'est l'effet voulu.",
   "QA:Pourquoi la sortie baisse en NUKE ?|Comme sur l'original, le mode NUKE limite en mur de brique et sort un peu moins fort : compensez avec OUTPUT.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('INPUT', '0 à 10,5 (déf. 5)', 'Niveau envoyé dans le compresseur : 4 dB par graduation, 5 = gain unitaire.'),
  ('ATTACK', '0 à 10,5 (déf. 5)', 'De 50 µs (0) à 30 ms (10).'),
  ('RELEASE', '0 à 10,5 (déf. 5)', 'De 50 ms (0) à 3,5 s (10).'),
  ('OUTPUT', '0 à 10,5 (déf. 5)', 'Gain de sortie : 4 dB par graduation, 5 = gain unitaire.'),
  ('MIX', '0 à 100 % (déf. 100)', 'Mélange sec (Dry) / compressé (Comp) : compression parallèle.'),
  ('RATIO', '1:1 à NUKE (déf. 6:1)', 'Bouton RATIO (défilement) ou clic sur un ratio (§ 5).'),
  ('DETECT / AUDIO', 'boutons', 'Options du détecteur et du son (§ 6).'),
  ('BYPASS', 'on / off', 'Contournement.'),
  ('ANALOG, SMOOTH', 'on / off', 'Saturation d\'entrée ; filtres doux de sortie (§ 6).'),
  ('CALIB', '−12 à +12 dB (déf. 0)', 'Trim d\'entrée compensé en sortie (§ 3).'),
 ],
 hd5=('Ratio', 'Caractère'),
 rows5=[('1:1', 'Pas de compression, seulement la couleur (DIST, HP).'),
        ('2:1', 'Seuil bas, genou très long (30 dB), nivellement doux ; le ratio monte jusqu\'à ~2,6:1.', ''),
        ('3:1', 'Genou 20 dB, ratio jusqu\'à ~4:1.', ''),
        ('4:1', 'Genou 14 dB, tend vers la limitation (jusqu\'à ~10:1).', ''),
        ('6:1', 'Genou 10 dB, pente douce puis prise ferme (jusqu\'à ~20:1).', ''),
        ('10:1 Opto', 'Détecteur optique à mémoire, genou court, relâchement en deux temps jusqu\'à ~20 s.', ''),
        ('20:1', 'Genou 2 dB, limitation.'),
        ('NUKE', 'Mur de brique (moins de 0,2 dB de dépassement), relâchement rapide puis lent.')],
)
EL8['EN'] = dict(
 sub="Character compressor inspired by the Distressor",
 cap="The RMEL8 panel (rendered from the plug-in code, green colour, default settings).",
 S=[
  ('1. Overview', [
   "<b>RMEL8</b> is inspired by the Empirical Labs Distressor, the studio's \"Swiss army knife\" compressor: from gentle 2:1 levelling to "
   "full crushing in NUKE, with harmonic distortion circuits that add grit. It suits everything: drums, bass, vocals, guitars, room.",
   "IMAGE",
   "Compression is set with <b>INPUT</b> (higher = more compression) and made up with <b>OUTPUT</b>: 5 = unity gain, 4 dB per step. Each "
   "ratio has its own threshold and knee. The top LEDs show gain reduction (1 to 26 dB); <b>1% THD</b> and <b>REDLINE</b> (3 % or output "
   "clipping) warn about distortion.",
   "<b>Signal flow</b>: input → CALIB → INPUT (ANALOG) → (AUDIO HP low cut) → VCA (RATIO, ATTACK, RELEASE, DETECT detector) → DIST 2 / DIST 3 "
   "distortion → OUTPUT → MIX → SMOOTH → CALIB compensation → 0 dBFS clipper. Latency: zero.",
  ]),
  ('2. Installation', install_en('RMEL8') + [presets_en(PEL)]),
  ('3. Calibration', cal('EN', 'RMEL8', "Reference: ratio <b>6:1</b> and <b>INPUT at 5</b>, a sine at 0 VU (−18 dBFS RMS) falls in the middle "
                         "of the knee (1 dB of reduction). <b>INPUT and OUTPUT at 5</b> = unity gain.")),
  ('4. Controls', ['TABLE']),
  ('5. Ratios', ['TABLE5']),
  ('6. DETECT, AUDIO and SMOOTH', [
   "BUL:The <b>DETECT</b> button steps through the detector options (LEDs next to it): <b>HP</b> (100 Hz low cut: bass pumps less), <b>BAND</b> "
   "(+9 dB emphasis at 6 kHz: reacts more to highs, a de-esser effect), <b>LINK</b> (stereo link).",
   "BUL:The <b>AUDIO</b> button steps through: <b>HP</b> (18 dB/oct low cut on the sound, −3 dB at 60 Hz), <b>DIST 2</b> (2nd harmonic, warm, "
   "mostly under compression and with fast release), <b>DIST 3</b> (3rd harmonic, more aggressive).",
   "BUL:<b>SMOOTH</b>: gentle output filters (low cut below 100 Hz, high cut from 5 kHz, 3 dB/oct) for a rounder sound.",
   "You can also click a ratio or a mode LED directly.",
  ]),
  ('7. Mouse and keyboard', None),
  ('8. Getting started', [
   "<b>1.</b> Choose a ratio. <b>2.</b> Raise <b>INPUT</b> to the reduction you want on the LEDs. <b>3.</b> Set ATTACK and RELEASE (<b>0 = "
   "fastest</b>, 10 = slowest). <b>4.</b> Make up with <b>OUTPUT</b>, comparing with BYPASS.",
   "BUL:<b>Vocals</b>: 3:1 or 4:1, ATTACK 5 to 7, RELEASE 3 to 5, DETECT BAND if the \"s\" sounds stick out.",
   "BUL:<b>Bass</b>: 10:1 Opto, ATTACK 5, RELEASE 5 to 7 (Bass Opto preset).",
   "BUL:<b>Drum room</b>: NUKE, fast ATTACK and RELEASE, DIST 2, then MIX 30 to 50 %.",
   "BUL:<b>Colour only</b>: ratio 1:1, DIST 2 or DIST 3: no compression, only the warmth circuits.",
  ]),
  ('9. FAQ', [
   "QA:The REDLINE LED lights.|Distortion goes above 3 % or the output clips: lower OUTPUT or INPUT, unless that is the effect you want.",
   "QA:Why does the output drop in NUKE?|As on the original, NUKE brick-wall limits and comes out a little quieter: make up with OUTPUT.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('INPUT', '0 to 10.5 (def. 5)', 'Level sent into the compressor: 4 dB per step, 5 = unity gain.'),
  ('ATTACK', '0 to 10.5 (def. 5)', 'From 50 µs (0) to 30 ms (10).'),
  ('RELEASE', '0 to 10.5 (def. 5)', 'From 50 ms (0) to 3.5 s (10).'),
  ('OUTPUT', '0 to 10.5 (def. 5)', 'Output gain: 4 dB per step, 5 = unity gain.'),
  ('MIX', '0 to 100 % (def. 100)', 'Dry / compressed (Comp) blend: parallel compression.'),
  ('RATIO', '1:1 to NUKE (def. 6:1)', 'RATIO button (steps) or click a ratio (§ 5).'),
  ('DETECT / AUDIO', 'buttons', 'Detector and sound options (§ 6).'),
  ('BYPASS', 'on / off', 'Bypass.'),
  ('ANALOG, SMOOTH', 'on / off', 'Input saturation; gentle output filters (§ 6).'),
  ('CALIB', '−12 to +12 dB (def. 0)', 'Input trim compensated at the output (§ 3).'),
 ],
 hd5=('Ratio', 'Character'),
 rows5=[('1:1', 'No compression, colour only (DIST, HP).'),
        ('2:1', 'Low threshold, very long knee (30 dB), gentle levelling; the ratio rises to ~2.6:1.'),
        ('3:1', '20 dB knee, ratio up to ~4:1.'),
        ('4:1', '14 dB knee, heads towards limiting (up to ~10:1).'),
        ('6:1', '10 dB knee, gentle slope then firm grip (up to ~20:1).'),
        ('10:1 Opto', 'Optical detector with memory, short knee, two-stage release up to ~20 s.'),
        ('20:1', '2 dB knee, limiting.'),
        ('NUKE', 'Brick wall (less than 0.2 dB overshoot), fast-then-slow release.')],
)

KB.update({
 'RM1982Gate': ("Tous les potards sont saisissables ; <b>inf</b> accepté pour RATIO, <b>off</b> pour LOOKAHEAD, SC HPF et SC LPF ; <b>1.5s</b> pour RELEASE.",
                "Every knob is typable; <b>inf</b> accepted for RATIO, <b>off</b> for LOOKAHEAD, SC HPF and SC LPF; <b>1.5s</b> for RELEASE."),
 'RM1982Transient': ("Tous les potards sont saisissables (ATTACK, PUMP, SUSTAIN, SPEED, OUTPUT).",
                     "Every knob is typable (ATTACK, PUMP, SUSTAIN, SPEED, OUTPUT)."),
 'RM1982dynawindow': ("Réglages saisissables : THRESHOLD, WINDOW, SC FILTER (<b>off</b> = OFF), OUTPUT. Les sélecteurs du bas se règlent d'un clic.",
                      "Typable controls: THRESHOLD, WINDOW, SC FILTER (<b>off</b> = OFF), OUTPUT. The bottom selectors are set with a click."),
 'RM33609': ("Les commutateurs rotatifs se tournent en glissant ; seul CALIB est saisissable au clavier.",
             "Rotary switches turn by dragging; only CALIB can be typed."),
 'RM9000JDYN': ("Réglages saisissables : RATIO (<b>inf</b> accepté), les deux THRESH, les deux RELEASE, RANGE (<b>off</b>), HOLD, CALIB, OUT.",
                "Typable controls: RATIO (<b>inf</b> accepted), both THRESH, both RELEASE, RANGE (<b>off</b>), HOLD, CALIB, OUT."),
 'RMEL8': ("Réglages saisissables : INPUT, ATTACK, RELEASE, OUTPUT, MIX, CALIB.", "Typable controls: INPUT, ATTACK, RELEASE, OUTPUT, MIX, CALIB."),
})
TM.update({
 'RM1982Gate': ("FabFilter et Pro-G sont des marques de FabFilter Software Instruments.", "FabFilter and Pro-G are trademarks of FabFilter Software Instruments."),
 'RM1982Transient': ('', ''), 'RM1982dynawindow': ('', ''),
 'RM33609': ("Neve est une marque d'AMS Neve Ltd.", "Neve is a trademark of AMS Neve Ltd."),
 'RM9000JDYN': ("SSL est une marque de Solid State Logic.", "SSL is a trademark of Solid State Logic."),
 'RMEL8': ("Distressor et Empirical Labs sont des marques d'Empirical Labs Inc.", "Distressor and Empirical Labs are trademarks of Empirical Labs Inc."),
})

if __name__ == '__main__':
    for P in (GATE, TR, DW, N33, J9, EL8):
        for lang in ('FR', 'EN'): print(build(P, lang))
