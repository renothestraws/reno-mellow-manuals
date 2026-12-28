# Manuel RMguitartuner (FR / EN)
# python3 make_manual_util2.py (dans plugins/) ; mise en page et textes communs de make_manual_dyn.py
from make_manual_dyn import KB, TM, build
from make_manual_eqcol1 import inst

PRE_FR = ("Accordages d'usine dans le menu <b>TUNING</b> (voir § 4). Vos propres accordages s'enregistrent comme presets REAPER : "
          "bouton <b>+</b> &gt; Save preset dans la fenêtre d'effet.")
PRE_EN = ("Factory tunings in the <b>TUNING</b> menu (see § 4). Save your own tunings as REAPER presets: <b>+</b> button &gt; "
          "Save preset in the FX window.")

GT = dict(name='RMguitartuner', img='rmguitartuner_face.png', version='1.1')
GT['FR'] = dict(
 sub="Accordeur chromatique pour guitare et basse",
 cap="La façade de RMguitartuner (rendu par le code du plug-in, couleur verte, mode GUITAR, un La grave joué 9 cents trop haut).",
 S=[
  ('1. Présentation', [
   "<b>RMguitartuner</b> est un accordeur simple et précis pour guitare et basse : il affiche la note jouée, son écart en cents et la "
   "fréquence mesurée. Il se place en tête de la piste de la guitare ou de la basse, ou sur une piste d'accordage dédiée. <b>Latence nulle</b>.",
   "IMAGE",
   "<b>Lecture</b> : la grande lettre indique la note la plus proche, avec son octave. L'échelle va de −50 à +50 cents. La flèche de "
   "gauche s'allume (rouge) quand la note est trop basse, celle de droite quand elle est trop haute ; les deux s'allument dans la "
   "couleur d'accent quand la corde est juste (à ±2 cents). En bas à gauche : la fréquence mesurée ; à droite : l'écart en cents.",
  ]),
  ('2. Installation', inst('FR', 'RMguitartuner', 'Utility', PRE_FR)),
  ('3. Réglages', ['TABLE']),
  ('4. Accordages', [
   "En mode <b>GUITAR</b> ou <b>BASS</b>, la rangée de cases montre les cordes de l'accordage, de la plus grave à la plus aiguë ; la "
   "case de la corde la plus proche de la note jouée s'allume.",
   "BUL:<b>Menu TUNING</b> (clic sur le nom de l'accordage) : guitare Standard, Drop D, Half step down, Whole step down, Drop C#, Drop C, "
   "Drop B, DADGAD, Open G, Open D, Open E, Open C, Open A, 7 cordes Standard et Drop A, 8 cordes Standard ; basse 4 cordes Standard, "
   "Drop D, Half step down, B E A D, 5 cordes Standard et Drop A, 6 cordes Standard.",
   "BUL:<b>Modifier une corde</b> : glisser ou molette sur la case = un demi-ton ; double-clic = taper la note (C2, F#1, Bb3…).",
   "BUL:<b>- / +</b> : retire ou ajoute une corde (4 à 8 cordes à la guitare, 4 à 6 à la basse). Un accordage modifié s'affiche « Custom ».",
   "En mode <b>CHROMATIC</b>, l'accordeur reconnaît toutes les notes, sans rangée de cordes.",
  ]),
  ('5. Dans la piste et la table de mixage', [
   "L'affichage de l'accordeur fonctionne aussi en petit, intégré au panneau de piste (TCP) ou à la table de mixage (MCP) : clic droit "
   "sur l'effet &gt; <b>Show in track controls</b> ou <b>Show in mixer</b>. Un clic sur l'affichage intégré ouvre la fenêtre complète.",
   "BUL:<b>Board Buddy</b> (script ReNo Mellow, version 1.2 ou plus récente) peut aussi montrer la note et les cents dans sa rangée d'afficheurs.",
  ]),
  ('6. Souris et clavier', None),
  ('7. Bien démarrer', [
   "<b>1.</b> Insérez RMguitartuner sur la piste de l'instrument. <b>2.</b> Choisissez <b>GUITAR</b> ou <b>BASS</b> et l'accordage. "
   "<b>3.</b> Jouez une corde à vide, laissez-la sonner et tournez la mécanique jusqu'à ce que les deux flèches s'allument.",
   "BUL:<b>Accorder en silence sur scène</b> : OUTPUT sur <b>MUTE</b> pendant l'accordage, puis revenez sur THRU.",
   "BUL:<b>Orchestre ou piano accordé autrement</b> : réglez A4 REFERENCE (430 à 450 Hz).",
  ]),
  ('8. Questions fréquentes', [
   "QA:La note saute ou l'affichage hésite.|Laissez sonner la corde après l'attaque, jouez près du chevalet et coupez les autres cordes.",
   "QA:Ma basse 5 cordes accordée très bas n'est pas détectée.|Choisissez un accordage qui contient la corde grave : la plage de "
   "détection s'étend à la corde la plus grave de l'accordage.",
  ]),
 ],
 hd=('Réglage', 'Plage', 'Effet'),
 rows=[
  ('MODE', 'CHROMATIC / GUITAR / BASS (déf. GUITAR)', 'Toutes les notes, ou les cordes d\'un accordage de guitare ou de basse.'),
  ('TUNING', 'menu', 'Choix de l\'accordage (§ 4).'),
  ('Cordes', 'cases, - / +', 'Note de chaque corde et nombre de cordes (§ 4).'),
  ('A4 REFERENCE', '430 à 450 Hz (déf. 440)', 'Fréquence du La de référence.'),
  ('OUTPUT', 'THRU / MUTE (déf. THRU)', 'Laisse passer le son ou le coupe pendant l\'accordage.'),
 ],
)
GT['EN'] = dict(
 sub="Chromatic tuner for guitar and bass",
 cap="The RMguitartuner panel (rendered from the plug-in code, green colour, GUITAR mode, a low A played 9 cents sharp).",
 S=[
  ('1. Overview', [
   "<b>RMguitartuner</b> is a simple, accurate tuner for guitar and bass: it shows the note being played, its offset in cents and the "
   "measured frequency. Put it first on the guitar or bass track, or on a dedicated tuning track. <b>Zero latency</b>.",
   "IMAGE",
   "<b>Reading it</b>: the big letter shows the nearest note, with its octave. The scale goes from −50 to +50 cents. The left arrow "
   "lights up (red) when the note is flat, the right one when it is sharp; both light up in the accent colour when the string is in "
   "tune (within ±2 cents). Bottom left: measured frequency; bottom right: offset in cents.",
  ]),
  ('2. Installation', inst('EN', 'RMguitartuner', 'Utility', PRE_EN)),
  ('3. Controls', ['TABLE']),
  ('4. Tunings', [
   "In <b>GUITAR</b> or <b>BASS</b> mode, the row of boxes shows the strings of the tuning, from lowest to highest; the box of the "
   "string closest to the note being played lights up.",
   "BUL:<b>TUNING menu</b> (click the tuning name): guitar Standard, Drop D, Half step down, Whole step down, Drop C#, Drop C, Drop B, "
   "DADGAD, Open G, Open D, Open E, Open C, Open A, 7-string Standard and Drop A, 8-string Standard; bass 4-string Standard, Drop D, "
   "Half step down, B E A D, 5-string Standard and Drop A, 6-string Standard.",
   "BUL:<b>Change a string</b>: drag or wheel on the box = one semitone; double-click = type the note (C2, F#1, Bb3…).",
   "BUL:<b>- / +</b>: removes or adds a string (4 to 8 strings on guitar, 4 to 6 on bass). A modified tuning shows as « Custom ».",
   "In <b>CHROMATIC</b> mode, the tuner recognises every note, with no row of strings.",
  ]),
  ('5. In the track panel and the mixer', [
   "The tuner display also works small, embedded in the track panel (TCP) or the mixer (MCP): right-click the FX &gt; <b>Show in "
   "track controls</b> or <b>Show in mixer</b>. A click on the embedded display opens the full window.",
   "BUL:<b>Board Buddy</b> (ReNo Mellow script, version 1.2 or later) can also show the note and cents in its meter row.",
  ]),
  ('6. Mouse and keyboard', None),
  ('7. Getting started', [
   "<b>1.</b> Insert RMguitartuner on the instrument track. <b>2.</b> Choose <b>GUITAR</b> or <b>BASS</b> and the tuning. "
   "<b>3.</b> Play an open string, let it ring and turn the tuning peg until both arrows light up.",
   "BUL:<b>Tune silently on stage</b>: OUTPUT on <b>MUTE</b> while tuning, then back to THRU.",
   "BUL:<b>Orchestra or piano tuned differently</b>: set A4 REFERENCE (430 to 450 Hz).",
  ]),
  ('8. FAQ', [
   "QA:The note jumps or the display hesitates.|Let the string ring after the attack, play near the bridge and mute the other strings.",
   "QA:My 5-string bass tuned very low is not detected.|Choose a tuning that contains the low string: the detection range extends "
   "down to the lowest string of the tuning.",
  ]),
 ],
 hd=('Control', 'Range', 'Effect'),
 rows=[
  ('MODE', 'CHROMATIC / GUITAR / BASS (def. GUITAR)', 'Every note, or the strings of a guitar or bass tuning.'),
  ('TUNING', 'menu', 'Tuning choice (§ 4).'),
  ('Strings', 'boxes, - / +', 'Note of each string and number of strings (§ 4).'),
  ('A4 REFERENCE', '430 to 450 Hz (def. 440)', 'Frequency of the reference A.'),
  ('OUTPUT', 'THRU / MUTE (def. THRU)', 'Lets the sound through or mutes it while tuning.'),
 ],
)

KB.update({
 'RMguitartuner': ("Clic sur la valeur A4 pour la taper ; double-clic sur une corde pour taper sa note (C2, F#1, Bb3…).",
                   "Click the A4 value to type it; double-click a string to type its note (C2, F#1, Bb3…)."),
})
TM.update({'RMguitartuner': ('', '')})

if __name__ == '__main__':
    for lang in ('FR', 'EN'): print(build(GT, lang))
