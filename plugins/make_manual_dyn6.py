# Manuel RMstreamer (FR / EN)
# python3 make_manual_dyn6.py (dans plugins/) ; mise en page et textes communs de make_manual_dyn.py
from make_manual_dyn import install_fr, install_en, KB, TM, build
from make_manual_dyn2 import presets_fr, presets_en

PSTR = "<b>Default</b>, <b>Talk Show</b>, <b>Music Stream</b>, <b>Church Room</b>, <b>Mix-Minus</b>, <b>Podcast</b>"
SR = dict(name='RMstreamer', img='rmstreamer_face.png', version='1.0')
SR['FR'] = dict(
 sub="Niveleur de livestream : trim, rider de sonie, détecteur de voix, compresseur, saturation et limiteur",
 cap="La façade de RMstreamer (rendu par le code du plug-in, couleur verte, réglages par défaut, sans signal).",
 S=[
  ('1. Présentation', [
   "<b>RMstreamer</b> réunit sur un seul bus tout ce qu'il faut pour envoyer un son régulier à un stream, un mix-minus ou un "
   "enregistrement : un <b>trim d'entrée</b> réglable automatiquement, un <b>rider</b> qui garde la sonie momentanée (LUFS, fenêtre de "
   "400 ms, normes ITU-R BS.1770 / EBU R128) près d'une cible, un <b>détecteur de voix</b> qui baisse la cible quand quelqu'un parle, "
   "un <b>compresseur</b> de type vari-mu, une <b>saturation</b> harmonique et un <b>limiteur</b> de sécurité.",
   "IMAGE",
   "<b>Chaîne du signal</b> : TRIM → rider (porte d'analyse, TARGET, VOICE OFFSET) → COMP → DRIVE → LIMIT. Le détecteur de voix pilote "
   "la cible, le compresseur et la saturation. Latence nulle par défaut.",
   "RMstreamer est fait pour un bus de mix complet (stream, diffusion). Sur une piste ou un bus individuel (une voix avec de la "
   "repisse, par exemple), préférez <b>RMstabilizer</b>. Sa chaîne s'inspire du projet libre Livestream Leveler ; le code est "
   "entièrement écrit par ReNo Mellow.",
  ]),
  ('2. Installation', install_fr('RMstreamer') + [presets_fr(PSTR)]),
  ('3. Réglages', ['TABLE']),
  ('4. Le rider et la porte d\'analyse', [
   "Le rider mesure la sonie momentanée et déplace le fader pour l'amener sur <b>TARGET</b>, dans la limite de <b>RANGE</b> et à la "
   "vitesse de <b>SPEED</b>. L'écran trace la sonie d'entrée (gris), de sortie (couleur) et la cible (pointillés) ; la bande du bas "
   "montre la porte d'analyse, la bande claire au-dessus les passages reconnus comme de la voix.",
   "<b>THRESHOLD</b> filtre seulement ce que l'analyse écoute : il ne coupe jamais le son. Sous le seuil (silences, bruit de salle), le "
   "gain n'est pas appliqué (0 dB), le fader devient gris et le rider garde sa valeur pour la phrase suivante : le bruit de fond n'est "
   "jamais remonté. <b>LISTEN</b> fait entendre ce que la porte laisse passer pendant le réglage.",
   "<b>LOOK-AHEAD</b> mesure 400 ms à l'avance pour que le gain bouge avant le changement de niveau : 400 ms de latence (compensée par "
   "REAPER), à réserver au mixage. Le fader revient à 0 dB à chaque départ de lecture ; <b>RESET</b> le fait à la main.",
  ]),
  ('5. Trim d\'entrée et LEARN', [
   "<b>TRIM</b> règle le niveau avant toute la chaîne (la porte d'analyse voit le signal après le trim). <b>LEARN</b> écoute 10 secondes "
   "de programme (lecture ou entrée armée) et règle le trim pour que la sonie moyenne arrive sur la cible : le rider part ainsi du bon "
   "niveau et garde toute sa plage pour les variations. Un nouveau clic pendant la mesure l'annule ; « No signal » s'affiche si la "
   "porte est restée fermée.",
  ]),
  ('6. Le détecteur de voix', [
   "Le détecteur tourne en permanence : la LED <b>DETECT</b>, l'état <b>VOICE</b> / <b>MUSIC</b> et la barre de probabilité montrent ce "
   "qu'il entend. Il s'appuie sur la part d'énergie dans la bande de la voix (300 à 3400 Hz), la modulation syllabique, la périodicité "
   "de la voix (80 à 400 Hz) et la part de grave.",
   "Quand <b>VOICE</b> est allumé, la cible baisse de <b>OFFSET</b> (6 LU par défaut) pendant la parole : la musique reste au niveau "
   "de la cible, la voix un peu en dessous. Les courtes pauses gardent l'état voix (1,5 s) ; une grosse caisse ou une entrée de basse "
   "repasse aussitôt en mode musique.",
   "BUL:Une voix sur un fond musical discret est reconnue ; sur un fond fort (environ −12 dB sous la voix), elle passe souvent pour de la musique.",
   "BUL:Le détecteur règle aussi le compresseur et la saturation : plus rapides et plus fermes sur la voix, plus doux sur la musique.",
  ]),
  ('7. Compression, saturation et limiteur', [
   "<b>COMP</b> (0 = éteint) : le taux grandit avec le niveau, comme un compresseur à lampes vari-mu ; le seuil suit la cible. "
   "Voix : 3 ms / 120 ms, plus ferme. Musique : 20 ms / 450 ms, plus doux. Le make-up suit la réduction moyenne.",
   "<b>DRIVE</b> (0 = éteint) : saturation de type lampe mélangée au son direct ; sur la voix, plus douce et plus riche en harmoniques paires.",
   "<b>LIMIT</b> et <b>CEILING</b> (−6 à −1 dB) : limiteur de sécurité en fin de chaîne. <b>TRUE PEAK</b> éteint : crête échantillon, "
   "latence nulle. TRUE PEAK allumé : détection suréchantillonnée 4×, anticipation de 1 ms, environ 1,2 ms de latence (compensée par "
   "REAPER). En bas à droite : réduction du compresseur, réduction du limiteur et crête de sortie. Pas d'écrêteur.",
  ]),
  ('8. Souris et clavier', None),
  ('9. Bien démarrer', [
   "<b>1.</b> Insérez RMstreamer en dernier sur le bus envoyé au stream. <b>2.</b> Lancez une source typique et cliquez <b>LEARN</b>. "
   "<b>3.</b> Montez THRESHOLD avec LISTEN allumé jusqu'à ne plus entendre le bruit de salle, puis éteignez LISTEN. <b>4.</b> Dosez COMP "
   "et laissez LIMIT allumé.",
   "BUL:<b>Émission parlée</b> : preset Talk Show ou Podcast.",
   "BUL:<b>Concert, musique en direct</b> : preset Music Stream (VOICE éteint, TRUE PEAK allumé).",
   "BUL:<b>Messe, conférence, salle</b> : preset Church Room.",
   "BUL:<b>Retour vers des intervenants à distance</b> : preset Mix-Minus.",
  ]),
  ('10. Questions fréquentes', [
   "QA:Peut-on l'utiliser en direct ?|Oui : LOOK-AHEAD et TRUE PEAK éteints, la latence est nulle. TRUE PEAK ajoute environ 1,2 ms.",
   "QA:Quelle différence avec RMstabilizer ?|RMstabilizer est un simple rider pour une piste ou un bus individuel. RMstreamer est une "
   "chaîne complète pour le mix final d'un stream, avec détecteur de voix, compresseur et limiteur.",
   "QA:Pourquoi ma voix est-elle plus basse que la musique ?|C'est VOICE OFFSET : éteignez VOICE ou baissez OFFSET.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('TARGET', '−36 à −6 LUFS (déf. −16)', 'Sonie momentanée à atteindre.'),
  ('RANGE', '1 à 24 dB (déf. ±9)', 'Correction maximale du rider, vers le haut ou vers le bas.'),
  ('SPEED', '100 à 3000 ms (déf. 1500)', 'Vitesse de suivi (le gain descend deux fois plus vite).'),
  ('THRESHOLD', '−80 à −10 dBFS (déf. −50)', 'Seuil de la porte d\'analyse (§ 4).'),
  ('LISTEN / LOOK-AHEAD', 'on / off', 'Écoute de la porte ; mesure 400 ms à l\'avance (§ 4).'),
  ('TRIM', '−24 à +24 dB (déf. 0)', 'Niveau d\'entrée ; LEARN le règle en 10 s (§ 5).'),
  ('VOICE / OFFSET', 'on / off ; 0 à 12 LU (déf. on, 6)', 'Baisse de la cible pendant la parole (§ 6).'),
  ('COMP', '0 à 10 (déf. 3)', 'Compression vari-mu ; 0 = éteint.'),
  ('DRIVE', '0 à 10 (déf. 0)', 'Saturation harmonique ; 0 = éteint.'),
  ('LIMIT / CEILING', 'on / off ; −6 à −1 dB (déf. on, −1)', 'Limiteur de fin de chaîne et son plafond.'),
  ('TRUE PEAK', 'on / off (déf. off)', 'Détection true peak, environ 1,2 ms de latence.'),
  ('RESET', 'bouton', 'Remet le fader du rider à 0 dB.'),
 ],
)
SR['EN'] = dict(
 sub="Livestream leveler: trim, loudness rider, voice detector, compressor, saturation and limiter",
 cap="The RMstreamer panel (rendered from the plug-in code, green colour, default settings, no signal).",
 S=[
  ('1. Overview', [
   "<b>RMstreamer</b> puts on a single bus everything needed to send an even sound to a stream, a mix-minus or a recording: an "
   "automatically adjustable <b>input trim</b>, a <b>rider</b> that keeps the momentary loudness (LUFS, 400 ms window, ITU-R BS.1770 / "
   "EBU R128) close to a target, a <b>voice detector</b> that lowers the target while someone speaks, a vari-mu style <b>compressor</b>, "
   "harmonic <b>saturation</b> and a safety <b>limiter</b>.",
   "IMAGE",
   "<b>Signal chain</b>: TRIM → rider (analysis gate, TARGET, VOICE OFFSET) → COMP → DRIVE → LIMIT. The voice detector drives the target, "
   "the compressor and the saturation. Zero latency by default.",
   "RMstreamer is meant for a full mix bus (stream, broadcast). On an individual track or bus (a vocal with bleed, for instance), use "
   "<b>RMstabilizer</b> instead. Its chain is inspired by the open-source Livestream Leveler project; the code is entirely written by "
   "ReNo Mellow.",
  ]),
  ('2. Installation', install_en('RMstreamer') + [presets_en(PSTR)]),
  ('3. Controls', ['TABLE']),
  ('4. The rider and the analysis gate', [
   "The rider measures the momentary loudness and moves the fader to bring it to <b>TARGET</b>, within <b>RANGE</b> and at the speed "
   "set by <b>SPEED</b>. The display plots input loudness (grey), output loudness (colour) and the target (dashed); the bottom strip "
   "shows the analysis gate, the light strip above it the passages recognised as voice.",
   "<b>THRESHOLD</b> only filters what the analysis listens to: it never mutes the sound. Below the threshold (silences, room noise), "
   "the gain is not applied (0 dB), the fader turns grey and the rider keeps its value for the next phrase: background noise is never "
   "pulled up. <b>LISTEN</b> lets you hear what the gate lets through while setting it.",
   "<b>LOOK-AHEAD</b> measures 400 ms ahead so the gain moves before the level changes: 400 ms of latency (compensated by REAPER), for "
   "mixing only. The fader goes back to 0 dB at each start of playback; <b>RESET</b> does it by hand.",
  ]),
  ('5. Input trim and LEARN', [
   "<b>TRIM</b> sets the level before the whole chain (the analysis gate sees the trimmed signal). <b>LEARN</b> listens to 10 seconds "
   "of programme (playback or armed input) and sets the trim so that the average loudness lands on the target: the rider then starts "
   "from the right level and keeps its whole range for the variations. Clicking again during the measurement cancels it; « No signal » "
   "shows if the gate stayed closed.",
  ]),
  ('6. The voice detector', [
   "The detector always runs: the <b>DETECT</b> LED, the <b>VOICE</b> / <b>MUSIC</b> state and the probability bar show what it hears. "
   "It relies on the share of energy in the voice band (300 to 3400 Hz), syllabic modulation, voice periodicity (80 to 400 Hz) and the "
   "share of low end.",
   "With <b>VOICE</b> on, the target goes down by <b>OFFSET</b> (6 LU by default) during speech: music stays at the target, the voice "
   "a little below. Short pauses keep the voice state (1.5 s); a kick or a bass entrance switches back to music at once.",
   "BUL:A voice over a quiet music bed is recognised; over a loud bed (about −12 dB under the voice) it is often taken for music.",
   "BUL:The detector also sets the compressor and the saturation: faster and firmer on voice, gentler on music.",
  ]),
  ('7. Compression, saturation and limiter', [
   "<b>COMP</b> (0 = off): the ratio grows with the level, like a vari-mu tube compressor; the threshold follows the target. "
   "Voice: 3 ms / 120 ms, firmer. Music: 20 ms / 450 ms, gentler. The make-up follows the average reduction.",
   "<b>DRIVE</b> (0 = off): tube-style saturation blended with the direct sound; on voice, softer and richer in even harmonics.",
   "<b>LIMIT</b> and <b>CEILING</b> (−6 to −1 dB): safety limiter at the end of the chain. <b>TRUE PEAK</b> off: sample peak, zero "
   "latency. TRUE PEAK on: 4× oversampled detection, 1 ms look-ahead, about 1.2 ms of latency (compensated by REAPER). Bottom right: "
   "compressor reduction, limiter reduction and output peak. No clipper.",
  ]),
  ('8. Mouse and keyboard', None),
  ('9. Getting started', [
   "<b>1.</b> Insert RMstreamer last on the bus sent to the stream. <b>2.</b> Play a typical source and click <b>LEARN</b>. "
   "<b>3.</b> Raise THRESHOLD with LISTEN on until the room noise disappears, then turn LISTEN off. <b>4.</b> Set COMP and keep LIMIT on.",
   "BUL:<b>Talk show</b>: Talk Show or Podcast preset.",
   "BUL:<b>Concert, live music</b>: Music Stream preset (VOICE off, TRUE PEAK on).",
   "BUL:<b>Service, conference, room</b>: Church Room preset.",
   "BUL:<b>Return feed to remote guests</b>: Mix-Minus preset.",
  ]),
  ('10. FAQ', [
   "QA:Can I use it live?|Yes: with LOOK-AHEAD and TRUE PEAK off, latency is zero. TRUE PEAK adds about 1.2 ms.",
   "QA:How is it different from RMstabilizer?|RMstabilizer is a simple rider for an individual track or bus. RMstreamer is a full "
   "chain for the final mix of a stream, with voice detector, compressor and limiter.",
   "QA:Why is my voice lower than the music?|That is VOICE OFFSET: turn VOICE off or lower OFFSET.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('TARGET', '−36 to −6 LUFS (def. −16)', 'Momentary loudness to reach.'),
  ('RANGE', '1 to 24 dB (def. ±9)', 'Maximum rider correction, up or down.'),
  ('SPEED', '100 to 3000 ms (def. 1500)', 'How fast the gain follows (the gain goes down twice as fast).'),
  ('THRESHOLD', '−80 to −10 dBFS (def. −50)', 'Analysis gate threshold (§ 4).'),
  ('LISTEN / LOOK-AHEAD', 'on / off', 'Hear the gate; measure 400 ms ahead (§ 4).'),
  ('TRIM', '−24 to +24 dB (def. 0)', 'Input level; LEARN sets it in 10 s (§ 5).'),
  ('VOICE / OFFSET', 'on / off; 0 to 12 LU (def. on, 6)', 'Lowers the target during speech (§ 6).'),
  ('COMP', '0 to 10 (def. 3)', 'Vari-mu compression; 0 = off.'),
  ('DRIVE', '0 to 10 (def. 0)', 'Harmonic saturation; 0 = off.'),
  ('LIMIT / CEILING', 'on / off; −6 to −1 dB (def. on, −1)', 'End-of-chain limiter and its ceiling.'),
  ('TRUE PEAK', 'on / off (def. off)', 'True peak detection, about 1.2 ms of latency.'),
  ('RESET', 'button', 'Puts the rider fader back to 0 dB.'),
 ],
)

KB.update({
 'RMstreamer': ("Clic sur la valeur affichée sous un potard pour la taper ; <b>off</b> éteint COMP ou DRIVE. Double-clic ou Ctrl-clic sur le fader = RESET.",
                "Click the value under a knob to type it; <b>off</b> turns COMP or DRIVE off. Double-click or Ctrl-click the fader = RESET."),
})
TM.update({'RMstreamer': ('', '')})

if __name__ == '__main__':
    for lang in ('FR', 'EN'): print(build(SR, lang))
