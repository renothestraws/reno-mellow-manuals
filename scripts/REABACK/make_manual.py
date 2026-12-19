# Generates the REABACK user manual, French and English
# (scripts/REABACK/REABACK_manuel_FR.pdf and REABACK_manual_EN.pdf).
# Usage: python3 make_manual.py [output folder]
import os
import sys

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table,
                                TableStyle, KeepTogether, PageBreak, ListFlowable, ListItem, Image)
from reportlab.platypus.tableofcontents import TableOfContents

VERSION = "1.22"
NAME = "REABACK"
FOLDER = "REABACK"
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://github.com/renothestraws/reno-mellow-manuals/raw/main/scripts/REABACK/"
URL_FR = BASE + "REABACK_manuel_FR.pdf"
URL_EN = BASE + "REABACK_manual_EN.pdf"
URL_INDEX = "https://raw.githubusercontent.com/renothestraws/reno-mellow-script/main/index.xml"
URL_PKG = "https://github.com/renothestraws/reno-mellow-script/raw/main/packages/REABACK.ReaperPkg"
URL_REPO = "https://github.com/renothestraws/reno-mellow-script"

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DV", FONT_DIR + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", FONT_DIR + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DVI", FONT_DIR + "DejaVuSans-Oblique.ttf"))
pdfmetrics.registerFont(TTFont("DVBI", FONT_DIR + "DejaVuSans-BoldOblique.ttf"))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DVB", italic="DVI", boldItalic="DVBI")

ACCENT = colors.HexColor("#2F6FB5")
DARK = colors.HexColor("#2B2D31")
GREY = colors.HexColor("#6B6F76")
LIGHT = colors.HexColor("#EDF2F8")

S = {
    "title": ParagraphStyle("title", fontName="DVB", fontSize=30, leading=36, alignment=TA_CENTER, textColor=DARK),
    "sub": ParagraphStyle("sub", fontName="DV", fontSize=13, leading=18, alignment=TA_CENTER, textColor=GREY),
    "center": ParagraphStyle("center", fontName="DV", fontSize=10, leading=14, alignment=TA_CENTER),
    "h1": ParagraphStyle("h1", fontName="DVB", fontSize=15, leading=19, spaceBefore=10, spaceAfter=6, textColor=ACCENT,
                         keepWithNext=1),
    "h2": ParagraphStyle("h2", fontName="DVB", fontSize=11.5, leading=15, spaceBefore=7, spaceAfter=3, textColor=DARK,
                         keepWithNext=1),
    "p": ParagraphStyle("p", fontName="DV", fontSize=10, leading=14, spaceAfter=5),
    "cell": ParagraphStyle("cell", fontName="DV", fontSize=9, leading=12),
    "cellb": ParagraphStyle("cellb", fontName="DVB", fontSize=9, leading=12),
    "cap": ParagraphStyle("cap", fontName="DVI", fontSize=8.5, leading=11, alignment=TA_CENTER, textColor=GREY,
                          spaceAfter=6),
    "toc1": ParagraphStyle("toc1", fontName="DV", fontSize=10.5, leading=16, leftIndent=8),
}

# ------------------------------------------------------------------ texts
T = {}
T["fr"] = {
    "file": "REABACK_manuel_FR.pdf",
    "sub": "Lancer ses backing tracks sur scène : une chanson = une région mère",
    "manual": "Manuel d'utilisation",
    "other": 'English version: <link href="%s" color="blue">%s</link>' % (URL_EN, "REABACK_manual_EN.pdf"),
    "toc": "Sommaire",
    "footer": "manuel",
    "page": "page",
    "cap": "Schéma simplifié",
    "head2": ("Élément", "Effet"),
    "head_g": ("Geste", "Effet"),
    "head_b": ("Bouton", "Effet"),
    "body": [
        ("h1", "1. Principe"),
        ("p", "REABACK transforme un projet REAPER en <b>setlist de scène</b>. Chaque chanson est une <b>région "
              "mère</b> placée sur la timeline ; REABACK les liste dans l'ordre du concert, leur donne les numéros "
              "1, 2, 3..., et permet de lancer un playback, de passer au suivant ou de revenir au précédent."),
        ("p", "L'ensemble comprend : la <b>fenêtre REABACK</b> (liste des régions et transport), des <b>actions "
              "isolées</b> pour un pédalier ou un clavier MIDI, une <b>page de télécommande</b> pour smartphone, un "
              "<b>prompteur</b> de paroles et d'accords pour tablette, la fenêtre <b>Reaback Set up</b> (préparation "
              "de la session), un <b>project template</b> et des <b>icônes</b> de barre d'outils."),
        ("h1", "2. Installation"),
        ("p", "<b>Prérequis :</b> REAPER et l'extension <b>ReaImGui</b> (Extensions &gt; ReaPack &gt; Browse "
              "packages &gt; ReaImGui, dans ReaTeam Extensions), puis redémarrer REAPER. L'extension <b>SWS</b> est "
              "conseillée (Count-in, navigation de secours) ; <b>js_ReaScriptAPI</b> est optionnelle (fenêtre « Save "
              "as » de l'export .txt)."),
        ("h2", "Avec ReaPack (recommandé, mises à jour automatiques)"),
        ("ol", ["Extensions &gt; ReaPack &gt; Import repositories, puis coller l'adresse :<br/>"
                "<font size=8>%s</font>" % URL_INDEX,
                "Extensions &gt; ReaPack &gt; Browse packages, chercher « REABACK », clic droit &gt; Install, puis Apply.",
                "Les mises à jour : Extensions &gt; ReaPack &gt; Synchronize packages."]),
        ("p", "ReaPack installe les scripts (et les ajoute à la liste d'actions), les pages web dans "
              "<b>reaper_www_root</b>, le template <b>ReaBack</b> dans ProjectTemplates et les icônes de barre d'outils."),
        ("h2", "Avec le paquet .ReaperPkg (REAPER 7.86 et plus)"),
        ("p", "Télécharger le paquet :<br/><font size=8>%s</font><br/>puis le glisser dans REAPER. Pas de mise à jour "
              "automatique." % URL_PKG),
        ("h2", "Installation manuelle"),
        ("p", "Télécharger le dossier <b>REABACK</b> du dépôt, puis charger et lancer <b>REABACK_Install.lua</b> dans "
              "la liste d'actions (Actions &gt; Show action list &gt; New action &gt; Load ReaScript). Il copie les "
              "scripts, les pages web, le template et les icônes."),
        ("h1", "3. Préparer le projet"),
        ("p", "Pour commencer une session : <b>File &gt; Project templates &gt; ReaBack</b>. Le template contient les "
              "pistes <b>Video</b> et <b>Image</b>, <b>Lyrics</b>, <b>Chords</b>, <b>Comment</b>, <b>Timecode</b>, "
              "<b>Click</b>, <b>Cues</b>, 16 pistes <b>Stems</b> et 4 pistes <b>MIDI</b>, ainsi que deux lignes de "
              "règle de régions : <b>Song</b> (les chansons) et <b>Structure</b> (les parties)."),
        ("p", "Placer une <b>région par chanson</b>, couvrant tout le morceau : c'est elle que REABACK lance. "
              "Laisser un peu d'espace entre deux chansons."),
        ("draw", "nested"),
        ("p", "Pour repérer les parties d'un morceau (couplet, refrain, solo), créer des régions <b>à l'intérieur</b> "
              "de la région mère : elles sont <b>imbriquées</b> (régions filles). Elles appartiennent à la chanson et "
              "ne comptent pas dans la setlist. Une région fille doit être strictement contenue dans sa mère ; un seul "
              "niveau d'imbrication est géré."),
        ("h1", "4. La fenêtre REABACK"),
        ("p", "Lancer l'action <b>REABACK</b> (icône de barre d'outils, allumée tant que la fenêtre est ouverte)."),
        ("draw", "window"),
        ("table_b", [
            ("Previous / Next", "Chanson précédente / suivante (seules les chansons comptent : régions nestées et chansons désactivées sont ignorées, et après la dernière chanson Next revient à la première ; la liste défile jusqu'à la chanson si elle n'est pas visible)."),
            ("Play/Stop", "Lance la lecture ; en lecture, voir section 8."),
            ("Stop", "En lecture : arrêt. Sans lecture : le curseur revient au début de la sélection temporelle."),
            ("Metronome", "Active ou coupe le métronome de REAPER."),
            ("Count-in", "Active ou coupe le compte avant la lecture (action SWS)."),
            ("Smooth seek", "Les changements de chanson attendent la fin de la mesure au lieu de couper net."),
            ("Live loop", "Boucle la partie en cours (section 9)."),
            ("Launch now", "Pendant le compte à rebours d'une pause : lance tout de suite la chanson suivante. À l'arrêt : joue la chanson au curseur (section 8)."),
            ("Zoom all", "Affiche tout le projet dans l'arrangement."),
            ("External Synchronization", "Fonction automatique de synchro externe (réglée avec Reaback Set up) : à l'arrêt ou en pause, la synchro externe est activée et attend le signal ; 5 s après le début de la lecture elle est coupée, et elle revient aussitôt à l'arrêt ou en pause. Allumé = fonction active, éteint = synchro coupée. Le même bouton existe dans la télécommande smartphone."),
            ("Apply IDs / Reset order / Export .txt", "Renumérote les régions, annule l'ordre non appliqué, exporte la liste."),
        ]),
        ("p", "Les boutons Metronome, Count-in, Smooth seek et Live loop passent en vert clair quand ils "
              "sont actifs, Launch now pendant un compte à rebours. Sous les boutons, une ligne annonce la suite : "
              "« Ready: » (la chanson au curseur), « After this song: Pause 4 s, then ... » pendant la lecture, "
              "« Next: ... in 3 s » pendant une pause, ou « Last song » sur la dernière chanson. Il n'y a plus de bouton "
              "Auto stop : REABACK gère lui-même cette option de REAPER (section 8)."),
        ("h1", "5. La liste des régions"),
        ("p", "Une ligne par chanson. Colonnes : <b>ID</b> (numéro actuel), <b>Name</b>, <b>At end</b> (ce qui se passe "
              "à la fin de la chanson, ou la boucle d'une région fille : section 8), <b>Duration</b> et <b>New ID</b> "
              "(numéro qui sera donné par Apply IDs, en orange quand il change ; cette colonne n'apparaît que lorsque "
              "l'ordre a été modifié). En bas, le <b>Total</b> compte les "
              "chansons actives, les pauses et les tours de boucle (« + » si une boucle est infinie : elle n'est comptée "
              "qu'une fois), puis « Songs only » donne la durée des chansons seules."),
        ("p", "<b>Fenêtre étroite</b> (dock, écran de portable réglé à 125 ou 150 %) : la colonne Name garde toujours "
              "une largeur minimale. Si la place manque, Duration n'affiche plus les millisecondes (la valeur exacte "
              "apparaît au survol), puis At end devient un menu compact par ligne : Stop, Pause N s ou Continue, les "
              "secondes de pause se réglant dans le menu ; pour une région fille, No loop, Until released ou N turns."),
        ("h2", "Couleurs"),
        ("table2", [
            ("Nom jaune, plus grand", "La chanson en cours de lecture."),
            ("Vert, italique", "Chanson couverte par la sélection temporelle (prête à jouer)."),
            ("Rouge, barré, « OFF »", "Chanson désactivée."),
            ("Bleu, « (n nested) »", "Région mère qui contient n régions imbriquées."),
        ]),
        ("h2", "Gestes à la souris"),
        ("table_g", [
            ("Clic", "Sélectionne la chanson et place la sélection temporelle dessus (seek fluide si la lecture tourne)."),
            ("Double-clic", "Lance la lecture de la chanson."),
            ("Shift+clic", "Renomme la chanson."),
            ("Ctrl+clic", "Zoom horizontal sur la chanson."),
            ("Alt+clic", "Désactive la chanson ; un nouvel Alt+clic la réactive."),
            ("Glisser-déposer", "Change l'ordre de la setlist (les régions filles suivent leur mère)."),
        ]),
        ("h1", "6. Construire la setlist"),
        ("p", "L'ordre de la liste devient l'ordre des ID quand on clique sur <b>Apply IDs</b>. Exemple : on glisse "
              "« Nuit blanche » en tête, la colonne New ID passe en orange, puis Apply IDs réécrit les numéros des "
              "régions dans REAPER. <b>Reset order</b> annule les déplacements non appliqués."),
        ("p", "<b>Régions filles :</b> leur ID est celui de la mère multiplié par 100, plus leur rang. Si la chanson 2 "
              "contient Couplet, Refrain et Solo, ils reçoivent 201, 202 et 203 ; si la chanson passe en position 1, "
              "ils deviennent 101, 102 et 103."),
        ("p", "<b>Limite :</b> les ID calculés doivent rester inférieurs à 10000. Au-delà, un avertissement rouge "
              "s'affiche et Apply IDs refuse de s'exécuter."),
        ("h1", "7. Désactiver, renommer"),
        ("p", "<b>Alt+clic</b> retire une chanson du set de ce soir sans la supprimer : elle devient rouge barrée, "
              "reçoit un ID à partir de 10000 (affiché « OFF »), sort des numéros et des durées, et ne peut plus être "
              "sélectionnée ni lancée (elle reste déplaçable). Penser à Apply IDs pour renuméroter les autres. "
              "<b>Shift+clic</b> ouvre « Rename region » (OK / Cancel, Entrée / Échap). (La colonne Comment des versions "
              "précédentes a été remplacée par At end en 1.17 ; les anciens commentaires restent dans le projet sans être "
              "affichés.)"),
        ("h2", "Sets de régions"),
        ("p", "Un <b>set</b> mémorise toute la configuration (ordre, noms, régions actives ou non, réglages At end et "
              "boucles : chaque set a les siens, par exemple un medley enchaîné dans un set et pas dans l'autre) sous "
              "un nom : « Concert complet », « Festival 40 min »... Saisir un nom puis <b>Save set</b> ; choisir un set "
              "dans la liste (le nombre entre parenthèses est celui de ses régions actives), puis <b>Load</b> ou <b>Delete set</b>. La case « Apply IDs immediately when loading a "
              "set » renumérote dès le chargement. Les régions sont mémorisées en entier : une chanson supprimée entre "
              "temps est recréée au chargement. Au chargement, chaque région reprend aussi l'état du set : une région "
              "désactivée par Alt+clic pour un set court redevient active en chargeant le set complet ; une région "
              "ajoutée au projet après l'enregistrement du set est désactivée (pour l'y mettre : la réactiver puis "
              "Save set). (Un set "
              "enregistré avant la version 1.18 ne connaît pas encore cet état : le charger, remettre les bonnes "
              "régions actives ou désactivées, puis Save set une fois. Avant la 1.19, un set de plus de 40 régions environ "
              "perdait ses dernières régions, souvent les régions filles : le réenregistrer aussi une fois.) Les sets "
              "sont dans le fichier du projet : "
              "l'enregistrer."),
        ("h1", "8. Le transport sur scène"),
        ("table_b", [
            ("Play/Stop", "Sans lecture : lance. En lecture avec boucle : coupe la boucle et place la sélection "
                          "temporelle sur la chanson mère en cours (elle se joue jusqu'à sa fin). En lecture sans "
                          "boucle : arrête."),
            ("Stop", "En lecture : arrêt (action 40328). Sans lecture : retour au début de la sélection temporelle."),
            ("Previous / Next", "Chanson précédente / suivante, avec Smooth seek si activé."),
        ]),
        ("p", "<b>Sélection automatique de la chanson :</b> dès que la lecture démarre, la région mère sous la tête "
              "de lecture est mise en sélection temporelle (depuis l'arrêt : la chanson au curseur d'édition, juste "
              "aussi avec le Count-in ; après une pause : la chanson à l'endroit de la pause). Fenêtre REABACK ouverte, "
              "cela marche quelle que soit la façon de lancer la lecture (bouton, barre d'espace, téléphone) ; l'action "
              "REABACK_PlayStop le fait toujours. Rien ne change si la boucle est active (Live loop)."),
        ("h2", "Fin de chaque chanson (colonne At end)"),
        ("table_b", [
            ("Stop", "La lecture s'arrête pile à la fin de la région et le curseur se place au début de la chanson "
                     "suivante : un simple Play/Stop la lance. Réglage par défaut."),
            ("Pause N s", "Même chose, puis compte à rebours de N secondes (4 par défaut, réglable dans la case, ou dans le menu en mode compact) et "
                          "relance automatique ; le Count-in joue s'il est allumé. Stop annule la relance, Launch now "
                          "lance tout de suite. Avec External Synchronization, la pause attend le signal externe."),
            ("Continue", "Enchaîne directement sur la chanson suivante, même si elle est ailleurs dans la timeline. Avec "
                         "Smooth seek allumé (réglé sur « fin de région »), le saut se fait sans coupure ; sinon le "
                         "script saute au mieux à la fin de la région."),
        ]),
        ("p", "La chanson suivante est celle d'en dessous dans la liste ; les chansons désactivées sont sautées. La "
              "dernière chanson s'arrête toujours (« Stop (last song) »). Si plusieurs lignes sont sélectionnées, "
              "changer le réglage d'une ligne le change pour toutes. Ces réglages ne fonctionnent que fenêtre REABACK "
              "ouverte : le script pilote lui-même l'option de REAPER « stop playback at end of loop » (elle remplace "
              "l'ancien bouton Auto stop) et la remet comme avant à la fermeture."),
        ("h2", "Boucles automatiques des régions filles"),
        ("p", "Sur une région fille, la case <b>Loop</b> fait boucler la région "
              "automatiquement dès que la lecture y entre. Le menu à côté choisit <b>Until released</b> (par défaut : "
              "boucle sans fin, libérée par Live loop ou Play/Stop, la lecture continue alors sans reboucler) ou "
              "<b>2 à 16 turns</b> (la région est jouée ce nombre de fois, puis la lecture continue seule). Une boucle "
              "à l'intérieur d'une autre boucle (fille de fille) se rejoue à chaque tour de la grande ; la renumérotation "
              "des IDs, elle, ne gère toujours qu'un niveau."),
        ("p", "<b>Scénario type :</b> régler la fin de chaque chanson (Pause 5 s entre deux titres, Continue pour un "
              "medley, Stop avant une présentation), cocher Loop sur le refrain que le chanteur aime prolonger, puis "
              "Save set. Sur scène : Play/Stop, REABACK enchaîne tout seul ; quand le chanteur est prêt à sortir du "
              "refrain, Play/Stop (ou Live loop) libère la boucle."),
        ("h1", "9. Live loop"),
        ("p", "<b>Live loop</b> boucle la partie en cours. Boucle coupée : le clic active la boucle et place la "
              "sélection temporelle sur la <b>région fille</b> à la position courante (la région mère s'il n'y en a "
              "pas). Boucle active : le clic coupe la boucle et remet la sélection sur la région mère. La position "
              "est celle de la lecture, ou du curseur d'édition à l'arrêt. Hors d'une chanson, rien ne se passe."),
        ("h1", "10. Actions isolées et raccourcis"),
        ("p", "Six scripts indépendants de la fenêtre, à associer à un raccourci clavier ou MIDI (pédalier) dans la "
              "liste d'actions ; ils ignorent les chansons désactivées. Les raccourcis sont à choisir librement : "
              "ceux de ce manuel sont des exemples."),
        ("table2", [
            ("REABACK_PlayStop", "Équivalent de Play/Stop (allumé pendant la lecture)."),
            ("REABACK_Stop", "Équivalent de Stop."),
            ("REABACK_Previous / REABACK_Next", "Chanson précédente / suivante."),
            ("REABACK_LiveLoop", "Équivalent de Live loop (allumé quand la boucle est active)."),
            ("REABACK_LaunchNow", "Pendant une pause : lance tout de suite la chanson suivante. À l'arrêt : joue la chanson au curseur (après un Stop, c'est déjà la suivante). Pendant la lecture : rien."),
        ]),
        ("p", "Exemple : un pédalier à 4 pédales sur le canal 1 : pédale 1 Previous, 2 Play/Stop, 3 Next, 4 Stop."),
        ("h1", "11. Télécommande par smartphone"),
        ("p", "La page <b>REABACK.html</b> affiche la setlist sur un téléphone relié au même réseau que "
              "l'ordinateur de scène, via l'interface web de REAPER."),
        ("ol", ["Preferences &gt; Control/OSC/web &gt; Add &gt; Web browser interface ; noter le port.",
                "Laisser la fenêtre REABACK ouverte dans REAPER (elle publie la liste).",
                "Sur le téléphone, ouvrir <font size=8>http://&lt;adresse IP de l'ordinateur&gt;:&lt;port&gt;/REABACK.html</font>."]),
        ("p", "En mode normal : état (« Playing / loop »), Previous, Play/Stop, Stop, Next, Metronome, Count-in, "
              "Launch now, Smooth seek, Follow et Live loop, la ligne qui annonce la suite (compte à rebours en grand "
              "pendant une pause) et, sous chaque nom, le réglage At end ou la boucle ; toucher = sélectionner, "
              "double-toucher = lancer. Le bouton <b>Edit</b> ajoute : flèches ▲/▼ pour déplacer, Rename, "
              "Disable/Enable, Stop / Pause / Continue (Pause demande la durée) ou Loop / nombre de tours, Apply IDs, Reset "
              "order, Export .txt et les sets. Le laisser fermé pendant le concert. Si le script REABACK n'est pas "
              "lancé, la page le signale ; le transport de base fonctionne quand même."),
        ("h1", "12. Le prompteur (tablette)"),
        ("p", "Le prompteur affiche en temps réel les <b>notes d'items</b> de trois pistes : celle dont le nom contient "
              "<b>Lyrics</b> (en <b>jaune</b>), <b>Chords</b> (en <b>rouge</b>) et <b>Comment</b> (en <b>blanc "
              "italique</b>), pendant la durée de chaque item. Il affiche aussi, en haut, le nom de la <b>région "
              "mère</b> en cours et, dessous, celui de la <b>région fille</b>. Dans une note, <b>&lt;br/&gt;</b> (ou &lt;br&gt;) marque un retour à la ligne ; la balise ne s'affiche pas sur la tablette."),
        ("draw", "prompter"),
        ("ol", ["Copier <b>Reaback-prompter.html</b> dans reaper_www_root (ReaPack le fait) et activer l'interface web.",
                "Lancer l'action <b>Reaback-prompter</b> (en arrière-plan, sans fenêtre ; la relancer l'arrête).",
                "Sur la tablette : <font size=8>http://&lt;adresse IP&gt;:&lt;port&gt;/Reaback-prompter.html</font>."]),
        ("p", "En bas : boutons <b>Lyrics</b>, <b>Chords</b>, <b>Comment</b> pour choisir ce qui reste à l'écran, "
              "<b>Next</b> (aperçu en pâle de l'item suivant), <b>A-</b> / <b>A+</b> (taille du texte) et plein écran ; "
              "un toucher sur le texte masque ou réaffiche la barre. Deux voyants en haut à droite : <b>PLAY</b> "
              "(vert), <b>PAUSE</b> (orange), <b>REC</b> (rouge) ou <b>STOP</b>, et <b>LOOP</b> (bleu) quand la boucle "
              "est active. À l'arrêt, le prompteur suit le curseur d'édition. Pendant une pause entre deux chansons "
              "(fenêtre REABACK ouverte), l'écran affiche en grand « NEXT », le titre suivant et le compte à rebours."),
        ("h1", "13. Reaback Set up"),
        ("p", "Fenêtre de raccourcis pour préparer la session. Chaque bouton cherche son action par son nom, puis par "
              "son numéro ; survoler un bouton montre l'action utilisée, et la ligne du bas indique ce qui a été "
              "exécuté."),
        ("h2", "Configuration"),
        ("p", "Audio device settings, MIDI devices (entrées, sorties : même page de REAPER), Web control surface, "
              "Project settings, Metronome settings, Routing matrix, Video window, External synchronization settings, "
              "Live preferences (voir plus bas)."),
        ("h2", "Session Built"),
        ("table2", [
            ("Project templates / Open project / Save project as...", "Fenêtres de REAPER correspondantes."),
            ("Media explorer", "Ouvre ou ferme le Media explorer."),
            ("Normalize", "Normalise les items sélectionnés."),
            ("Insert tempo change marker", "Marqueur de tempo au curseur d'édition."),
            ("Time selection to selected items", "Sélection temporelle sur les items sélectionnés."),
            ("Region from time selection", "Crée une région sur la sélection temporelle."),
            ("Lyrics / Chords / Comment item + notes", "Crée un item vide sur la sélection temporelle, sur la piste "
                          "dont le nom contient Lyrics / Chords / Comment, ouvre ses notes, puis décale la sélection "
                          "temporelle vers la droite de sa longueur : on enchaîne les lignes."),
            ("MIDI item + MIDI editor", "Item MIDI vide sur la sélection, sur la piste sélectionnée, ouvert dans "
                          "l'éditeur MIDI (docké, synchronisé à l'arrangement si l'action existe)."),
            ("Timecode track", "Piste dont le nom contient Timecode : vidée, sans envoi au master, timecode generator "
                          "sur tout le projet, propriétés de la source ouvertes."),
            ("Lock / Unlock items of the region", "Verrouille ou déverrouille les items qui commencent dans la "
                          "région la plus large sous le curseur d'édition (même si leur fin dépasse) ; "
                          "sans région, la sélection temporelle sert de zone."),
            ("Windows set manager", "Fenêtre des window sets (screensets) de REAPER."),
            ("Create subtitle track", "Les notes des items vides de la piste Lyrics deviennent des sous-titres "
                          "incrustés dans la vidéo (voir plus bas)."),
            ("Subtitle style", "Ouvre le Video processor des sous-titres pour régler leur apparence."),
        ]),
        ("h2", "Live preferences (bouton 10)"),
        ("p", "Ouvre une fenêtre qui applique en un clic les <b>préférences de REAPER pour la scène</b> : ouvrir le "
              "dernier projet au démarrage, créer les nouveaux projets avec le template <b>ReaBack</b> (avec proposition "
              "d'enregistrer et ouverture des Project settings), Seeking (clic sur la règle seulement, <b>smooth seek</b> "
              "jusqu'au marqueur ou à la région suivante), carte son qui reste ouverte à l'arrêt, tiny fade in coupé, "
              "boutons des items et réglages vidéo. En haut, l'état des extensions (ReaImGui, js_ReaScriptAPI, ReaPack, "
              "SWS) : vert si chargée, rouge avec la façon de l'installer sinon. <b>SWS</b> est nécessaire pour écrire "
              "les préférences."),
        ("table2", [
            ("Capture my current settings", "Sur un REAPER déjà réglé pour la scène : enregistre les valeurs actuelles "
                          "dans le profil <font size=8>Data/REABACK/live_prefs.txt</font> (à copier sur un autre ordinateur)."),
            ("State", "<b>Live value</b> (vert) : le réglage est déjà à la valeur de scène ; <b>Different</b> : il sera "
                          "changé par Apply ; <b>Not found: use Learn</b> : le réglage n'a pas été détecté."),
            ("Learn", "Trouve un réglage non détecté : les Préférences s'ouvrent ; changer le réglage, Apply, le remettre "
                          "à la valeur de scène, Apply, puis <b>Done</b>."),
            ("Apply checked settings", "Écrit les réglages cochés. Les anciennes valeurs sont gardées ; le template "
                          "ReaBack utilisé est celui de l'ordinateur."),
            ("Restore previous values", "Remet les valeurs d'avant le dernier Apply."),
            ("ReaImGui settings", "Réglages de l'extension ReaImGui, à faire à la main : la liste est affichée et un "
                          "bouton ouvre la page des Préférences."),
        ]),
        ("p", "REAPER enregistre ses préférences dans reaper.ini à sa fermeture."),
        ("h2", "Sous-titres vidéo (boutons 17 et 18)"),
        ("p", "Les paroles saisies dans les notes des items vides de la piste <b>Lyrics</b> (bouton 9) peuvent "
              "s'afficher en sous-titres sur la vidéo, aux mêmes moments que les items."),
        ("ol", ["Cliquer sur <b>Create subtitle track</b> : la piste <b>Subtitles</b> est créée tout en haut du projet "
                "(les pistes du haut passent au-dessus de la vidéo), avec un seul <b>Video processor</b> en effet de "
                "piste qui contient tous les sous-titres (début, fin, lignes de texte).",
                "Cliquer sur <b>Subtitle style</b> pour régler l'apparence, une fois pour tous les sous-titres : "
                "curseurs de taille, position verticale et horizontale, luminosité et opacité du texte et du fond, "
                "marge du fond et interligne. La police (<b>Impact</b> par défaut) et le gras ou l'italique se "
                "changent dans les premières lignes du code (font=..., fontflags=...), puis Ctrl+S.",
                "Après avoir modifié les paroles, recliquer sur <b>Create subtitle track</b> : seuls les sous-titres "
                "sont réécrits, le style et les curseurs sont conservés."]),
        ("p", "Une note sur plusieurs lignes donne plusieurs lignes de sous-titre, centrées. La piste Subtitles "
              "contient un item MIDI vide sur toute la durée du projet : il garantit que la piste participe toujours "
              "à la vidéo. Garder la piste Subtitles au-dessus de la piste vidéo."),
        ("h1", "14. Export to B.Beat"),
        ("p", "Section en bas de la fenêtre <b>Reaback Set up</b>. Elle prépare tout ce qu'il faut pour le <b>B.Beat</b> "
              "de M-Live (et son logiciel <b>B.Beat Manager</b>) : plus besoin d'exporter chaque piste à la main ni de "
              "resynchroniser les paroles. Pour chaque chanson cochée (région mère), un dossier <font size=8>Export to "
              "BBeat/&lt;CHANSON&gt;</font> est créé à côté du fichier .rpp, puis vidé et refait à chaque export."),
        ("h2", "Préparer l'export"),
        ("ol", ["Enregistrer le projet (l'export se fait à côté du .rpp).",
                "Cocher les chansons dans la liste (<b>All</b> / <b>None</b>). Chaque ligne a ses boutons "
                "<b>Copy title</b> (copie le nom, à coller comme titre dans le Manager) et <b>Open folder</b>.",
                "Sélectionner dans REAPER les pistes à exporter : elles apparaissent dans le tableau.",
                "Régler pour chaque piste le <b>Type</b>, la sortie <b>Out</b> du B.Beat et le <b>File name</b>.",
                "Cliquer sur <b>Export ... song(s) to B.Beat</b>."]),
        ("h2", "Types de piste"),
        ("table2", [
            ("Audio", "Un WAV 24 bits par piste, après effets et fader (sans les effets du master), mono ou stéréo "
                      "selon l'Out. Nommé <font size=8>&lt;Out&gt;-&lt;NOM&gt;-&lt;CHANSON&gt;.wav</font> "
                      "(ex. 1-2-KEYS-…) : le Manager lit ce préfixe pour attribuer la sortie. L'envoi vers le master "
                      "est activé le temps du rendu puis remis comme avant."),
            ("MIDI", "Toutes les pistes MIDI sont fusionnées dans un seul <font size=8>&lt;CHANSON&gt;.mid</font> "
                     "(le B.Beat n'en accepte qu'un), canaux inchangés."),
            ("Video", "Rendue en <font size=8>&lt;CHANSON&gt;.mp4</font>. Par défaut, le <b>preset B.Beat</b> intégré : "
                      "H.264 10 Mbps, 1920 x 1080, 25 fps (encodeur Windows Media), rien à régler. Pour d'autres réglages "
                      "(obligatoire sur macOS) : <b>Render dialog...</b>, format H.264, Save, puis <b>Capture from Render "
                      "dialog</b> ; <b>Use B.Beat preset</b> revient au preset."),
            ("PDF", "Une grille d'accords par piste : les notes de ses items placées dans les mesures, les parties "
                    "(régions imbriquées) en début de ligne, les commentaires de la piste Comment en italique. "
                    "Le Manager accepte plusieurs PDF (un par instrument)."),
            ("Lyrics", "Paroles de la piste Lyrics dans le .mid, lues par le prompteur du B.Beat (début de l'item = "
                       "temps de la ligne ; plus d'une seconde de silence = écran vidé). Out <b>MIDI + PDF</b> : "
                       "en plus, une feuille de paroles PDF."),
            ("Skip", "Piste non exportée."),
        ]),
        ("p", "Le préfixe du nom des pistes sert de réglage de départ : « 1-2-KEYS » donne Out 1-2 et le nom KEYS. "
              "Sorties 1 à 16 (mono) ou paires 1-2 à 15-16 (stéréo) ; le total ne doit pas dépasser 16 canaux "
              "(affiché en rouge). <b>Reset from track names</b> recalcule les réglages des pistes sélectionnées."),
        ("h2", "Click, templates et import"),
        ("p", "La ligne <b>Click (metronome)</b> écrit un click d'après la carte de tempo et de mesures (accent sur "
              "le premier temps), nommé « … REAPER » pour ne jamais prendre le nom d'une piste de click de la session. "
              "Le Manager le reconnaît automatiquement (famille click). <b>Save as...</b> enregistre les réglages "
              "comme <b>template de sortie</b>, commun à tous les projets ; <b>Load</b> l'applique aux pistes "
              "sélectionnées en les reconnaissant par leur nom."),
        ("ol", ["Dans le B.Beat Manager : <b>Create new AUDIO PROJECT</b>, coller le titre (Copy title).",
                "<b>Open folder</b>, tout sélectionner (Ctrl+A) et glisser les fichiers (pas le dossier) sur la zone "
                "grise, case « The file name starts with the output number » cochée.",
                "Les pages des PDF se synchronisent dans SCORES (Sync. Next Page)."]),
        ("h1", "15. Icônes et questions fréquentes"),
        ("p", "Neuf icônes (trois états : normal, survol, actif) sont installées dans Data/toolbar_icons : clic droit "
              "sur une barre d'outils &gt; Customize toolbar &gt; Choose icon, puis l'icône du même nom. Redémarrer "
              "REAPER si elles n'apparaissent pas. Les icônes s'allument selon l'état : fenêtres REABACK, Set up et "
              "prompteur tant qu'ils tournent, Play/Stop en lecture, Live loop quand la boucle est active."),
        ("qa", [
            ("La fenêtre ne s'ouvre pas.", "ReaImGui n'est pas installé : l'installer via ReaPack et redémarrer REAPER."),
            ("Live preferences : Apply est grisé.", "SWS n'est pas installé : l'installer et redémarrer REAPER."),
            ("Le bouton Count-in ne fait rien.", "SWS n'est pas installé ou l'action n'existe pas dans votre version."),
            ("Apply IDs refuse.", "Un ID calculé dépasse 9999 (avertissement rouge) : réduire les chansons ou les imbrications."),
            ("Une partie est traitée comme une chanson.", "Elle dépasse de sa mère ou partage ses bornes : la rentrer strictement dedans."),
            ("Next ne trouve plus une chanson.", "Elle est désactivée (rouge barré) : Alt+clic pour la réactiver."),
            ("La page smartphone / le prompteur n'affichent rien.", "Le script REABACK / Reaback-prompter n'est pas lancé dans REAPER."),
            ("Le prompteur reste vide sur une vieille tablette (seuls STOP / LOOP s'affichent).", "Mettre à jour vers la version 1.15 : la page est compatible avec les anciens navigateurs (Samsung Internet, ancien Chrome). Vider ensuite le cache du navigateur de la tablette."),
            ("Les retours à la ligne des notes s'affichent mal.", "Mettre à jour vers la version 1.3 (le prompteur y décode correctement le texte)."),
            ("Export to B.Beat : un stem est silencieux.", "La piste est mutée ou un solo est actif sur une autre piste : un stem rend la piste telle qu'on l'entend."),
            ("Les sous-titres ne s'affichent pas.", "La piste Subtitles doit être au-dessus de la piste vidéo, et les items de la piste Lyrics doivent être des items vides avec des notes ; recliquer sur Create subtitle track après chaque modification des paroles."),
            ("Export to B.Beat : pas de vidéo.", "Aucune piste n'est réglée sur Video, ou (macOS) le preset Windows Media n'existe pas : capturer un format H.264 (Render dialog..., puis Capture from Render dialog)."),
        ]),
    ],
}

T["en"] = {
    "file": "REABACK_manual_EN.pdf",
    "sub": "Launch your backing tracks on stage: one song = one parent region",
    "manual": "User manual",
    "other": 'Version française : <link href="%s" color="blue">%s</link>' % (URL_FR, "REABACK_manuel_FR.pdf"),
    "toc": "Contents",
    "footer": "manual",
    "page": "page",
    "cap": "Simplified drawing",
    "head2": ("Item", "Effect"),
    "head_g": ("Gesture", "Effect"),
    "head_b": ("Button", "Effect"),
    "body": [
        ("h1", "1. Concept"),
        ("p", "REABACK turns a REAPER project into a <b>stage setlist</b>. Each song is a <b>parent region</b> on the "
              "timeline; REABACK lists them in concert order, numbers them 1, 2, 3..., and lets you start a backing "
              "track, jump to the next one or go back to the previous one."),
        ("p", "The package includes: the <b>REABACK window</b> (region list and transport), <b>stand-alone actions</b> "
              "for a MIDI footswitch or keyboard, a <b>remote-control page</b> for smartphones, a lyrics and chords "
              "<b>prompter</b> for tablets, the <b>Reaback Set up</b> window (session preparation), a <b>project "
              "template</b> and toolbar <b>icons</b>."),
        ("h1", "2. Installation"),
        ("p", "<b>Requirements:</b> REAPER and the <b>ReaImGui</b> extension (Extensions &gt; ReaPack &gt; Browse "
              "packages &gt; ReaImGui, in ReaTeam Extensions), then restart REAPER. The <b>SWS</b> extension is "
              "recommended (Count-in, fallback navigation); <b>js_ReaScriptAPI</b> is optional (« Save as » window of "
              "the .txt export)."),
        ("h2", "With ReaPack (recommended, automatic updates)"),
        ("ol", ["Extensions &gt; ReaPack &gt; Import repositories, then paste the address:<br/>"
                "<font size=8>%s</font>" % URL_INDEX,
                "Extensions &gt; ReaPack &gt; Browse packages, search « REABACK », right-click &gt; Install, then Apply.",
                "Updates: Extensions &gt; ReaPack &gt; Synchronize packages."]),
        ("p", "ReaPack installs the scripts (and adds them to the action list), the web pages in "
              "<b>reaper_www_root</b>, the <b>ReaBack</b> template in ProjectTemplates and the toolbar icons."),
        ("h2", "With the .ReaperPkg package (REAPER 7.86 and later)"),
        ("p", "Download the package:<br/><font size=8>%s</font><br/>then drag it into REAPER. No automatic "
              "updates." % URL_PKG),
        ("h2", "Manual installation"),
        ("p", "Download the <b>REABACK</b> folder of the repository, then load and run <b>REABACK_Install.lua</b> in the "
              "action list (Actions &gt; Show action list &gt; New action &gt; Load ReaScript). It copies the scripts, "
              "the web pages, the template and the icons."),
        ("h1", "3. Preparing the project"),
        ("p", "To start a session: <b>File &gt; Project templates &gt; ReaBack</b>. The template contains the "
              "<b>Video</b> and <b>Image</b>, <b>Lyrics</b>, <b>Chords</b>, <b>Comment</b>, <b>Timecode</b>, "
              "<b>Click</b> and <b>Cues</b> tracks, 16 <b>Stems</b> tracks and 4 <b>MIDI</b> tracks, plus two region "
              "ruler lanes: <b>Song</b> (the songs) and <b>Structure</b> (the parts)."),
        ("p", "Put <b>one region per song</b>, covering the whole track: this is what REABACK launches. Leave a little "
              "space between two songs."),
        ("draw", "nested"),
        ("p", "To mark the parts of a song (verse, chorus, solo), create regions <b>inside</b> the parent region: they "
              "are <b>nested</b> (child regions). They belong to the song and do not count in the setlist. A child "
              "region must be strictly inside its parent; only one nesting level is handled."),
        ("h1", "4. The REABACK window"),
        ("p", "Run the <b>REABACK</b> action (toolbar icon, lit while the window is open)."),
        ("draw", "window"),
        ("table_b", [
            ("Previous / Next", "Previous / next song (only songs count: nested and disabled regions are skipped, and after the last song Next returns to the first; the list scrolls to the song if it is out of view)."),
            ("Play/Stop", "Starts playback; during playback, see section 8."),
            ("Stop", "While playing: stop. When stopped: the cursor returns to the start of the time selection."),
            ("Metronome", "Turns REAPER's metronome on or off."),
            ("Count-in", "Turns the count-in before playback on or off (SWS action)."),
            ("Smooth seek", "Song changes wait for the end of the measure instead of cutting."),
            ("Live loop", "Loops the current part (section 9)."),
            ("Launch now", "During a pause countdown: starts the next song at once. When stopped: plays the song at the cursor (section 8)."),
            ("Zoom all", "Shows the whole project in the arrange view."),
            ("External Synchronization", "Automatic external sync (set up with Reaback Set up): when stopped or paused, external sync is on and waits for the signal; 5 s after playback starts it is switched off, and it comes back at once on the next stop or pause. Lit = function active, off = sync switched off. The same button is in the smartphone remote."),
            ("Apply IDs / Reset order / Export .txt", "Renumber the regions, cancel the pending order, export the list."),
        ]),
        ("p", "Metronome, Count-in, Smooth seek and Live loop turn light green when active, Launch now during a "
              "countdown. Below the buttons, a line tells what comes next: « Ready: » (song at the cursor), « After this "
              "song: Pause 4 s, then ... » while playing, « Next: ... in 3 s » during a pause, or « Last song ». There is "
              "no Auto stop button any more: REABACK handles that REAPER option itself (section 8)."),
        ("h1", "5. The region list"),
        ("p", "One row per song. Columns: <b>ID</b> (current number), <b>Name</b>, <b>At end</b> (what happens at the "
              "end of the song, or the loop of a child region: section 8), <b>Duration</b> and <b>New ID</b> (number "
              "Apply IDs will give, orange when it changes; this column only appears once the order has been changed). At the bottom, the <b>Total</b> counts enabled songs, pauses "
              "and loop turns (« + » when a loop is endless: it is counted once), then « Songs only » gives the songs alone."),
        ("p", "<b>Narrow window</b> (docked, laptop screen set to 125 or 150 %): the Name column always keeps a minimum "
              "width. When space runs short, Duration drops the milliseconds (the exact value shows on hover), then At end "
              "becomes one compact menu per row: Stop, Pause N s or Continue, the pause seconds being set inside the menu; "
              "for a child region, No loop, Until released or N turns."),
        ("h2", "Colours"),
        ("table2", [
            ("Yellow, larger name", "The song being played."),
            ("Green, italic", "Song covered by the time selection (ready to play)."),
            ("Red, struck through, « OFF »", "Disabled song."),
            ("Blue, « (n nested) »", "Parent region containing n nested regions."),
        ]),
        ("h2", "Mouse gestures"),
        ("table_g", [
            ("Click", "Selects the song and puts the time selection on it (smooth seek while playing)."),
            ("Double-click", "Plays the song."),
            ("Shift+click", "Renames the song."),
            ("Ctrl+click", "Horizontal zoom on the song."),
            ("Alt+click", "Disables the song; another Alt+click enables it again."),
            ("Drag and drop", "Changes the setlist order (child regions follow their parent)."),
        ]),
        ("h1", "6. Building the setlist"),
        ("p", "The order of the list becomes the order of the IDs when you click <b>Apply IDs</b>. Example: drag "
              "« Nuit blanche » to the top, the New ID column turns orange, then Apply IDs rewrites the region numbers "
              "in REAPER. <b>Reset order</b> cancels the moves not yet applied."),
        ("p", "<b>Child regions:</b> their ID is the parent's ID times 100, plus their rank. If song 2 contains Verse, "
              "Chorus and Solo, they get 201, 202 and 203; if the song moves to position 1, they become 101, 102 and "
              "103."),
        ("p", "<b>Limit:</b> computed IDs must stay below 10000. Beyond that, a red warning appears and Apply IDs "
              "refuses to run."),
        ("h1", "7. Disabling, renaming"),
        ("p", "<b>Alt+click</b> removes a song from tonight's set without deleting it: it turns red and struck "
              "through, gets an ID from 10000 (shown « OFF »), leaves the numbering and the durations, and can no "
              "longer be selected or played (it can still be dragged). Remember to Apply IDs to renumber the others. "
              "<b>Shift+click</b> opens « Rename region » (OK / Cancel, Enter / Esc). (The Comment column of earlier "
              "versions was replaced by At end in 1.17; old comments stay in the project but are no longer shown.)"),
        ("h2", "Region sets"),
        ("p", "A <b>set</b> remembers the whole configuration (order, names, enabled or disabled regions, At end "
              "settings and loops: each set has its own, e.g. a medley chained in one set and not in another) "
              "under a name: « Full show », « Festival 40 min »... Type a name then <b>Save set</b>; choose a set in "
              "the list (the number in brackets is its count of enabled regions), then <b>Load</b> or <b>Delete set</b>. The « Apply IDs immediately when loading a set » box "
              "renumbers on load. Regions are stored completely: a song deleted in the meantime is recreated on load. "
              "On load, each region also gets back its state in the set: a region disabled with Alt+click for a short "
              "set is enabled again when the full set is loaded; a region added to the project after the set was saved is "
              "disabled (to add it: enable it, then Save set). (A set saved before version 1.18 does not know this "
              "state yet: load it, set the right regions enabled or disabled, then Save set once. Before 1.19, a set of more "
              "than about 40 regions lost its last regions, often the child regions: save it again once too.) "
              "Sets live in the project file: save it."),
        ("h1", "8. Transport on stage"),
        ("table_b", [
            ("Play/Stop", "Stopped: starts. Playing with repeat on: turns repeat off and puts the time selection on "
                          "the current parent song (it plays to its end). Playing with repeat off: stops."),
            ("Stop", "Playing: stop (action 40328). Stopped: back to the start of the time selection."),
            ("Previous / Next", "Previous / next song, with Smooth seek if enabled."),
        ]),
        ("p", "<b>Automatic song selection:</b> as soon as playback starts, the parent region under the play "
              "position is time-selected (from stop: the song at the edit cursor, also correct with Count-in; after a "
              "pause: the song where playback was paused). With the REABACK window open this works however playback "
              "is started (button, space bar, phone); the REABACK_PlayStop action always does it. Nothing changes when "
              "repeat is on (Live loop)."),
        ("h2", "End of each song (At end column)"),
        ("table_b", [
            ("Stop", "Playback stops exactly at the end of the region and the cursor goes to the start of the next song: "
                     "a simple Play/Stop starts it. Default setting."),
            ("Pause N s", "Same, then a countdown of N seconds (4 by default, set in the box, or inside the menu in compact mode) and automatic restart; "
                          "Count-in plays if it is on. Stop cancels the restart, Launch now starts at once. With External "
                          "Synchronization, the pause waits for the external signal."),
            ("Continue", "Goes straight on to the next song, even if it is elsewhere in the timeline. With Smooth seek on "
                         "(set to « end of region ») the jump is seamless; otherwise the script jumps as well as it can at "
                         "the end of the region."),
        ]),
        ("p", "The next song is the one below in the list; disabled songs are skipped. The last song always stops "
              "(« Stop (last song) »). When several rows are selected, changing one row changes them all. These settings "
              "only work while the REABACK window is open: the script drives REAPER's « stop playback at end of loop » "
              "option itself (it replaces the old Auto stop button) and puts it back as it was when the window closes."),
        ("h2", "Automatic loops of child regions"),
        ("p", "On a child region, the <b>Loop</b> box loops the region automatically as "
              "soon as playback enters it. The menu next to it chooses <b>Until released</b> (default: endless loop, "
              "released by Live loop or Play/Stop, playback then goes on without looping again) or <b>2 to 16 turns</b> "
              "(the region plays that many times, then playback goes on by itself). A loop inside another loop is "
              "(child of a child) is played again on each turn of the outer one; ID renumbering still handles one level only."),
        ("p", "<b>Typical scenario:</b> set the end of each song (Pause 5 s between two titles, Continue for a medley, "
              "Stop before a talk), tick Loop on the chorus the singer likes to stretch, then Save set. On stage: "
              "Play/Stop, REABACK chains everything; when the singer is ready to leave the chorus, Play/Stop (or Live "
              "loop) releases the loop."),
        ("h1", "9. Live loop"),
        ("p", "<b>Live loop</b> loops the current part. Repeat off: the click turns repeat on and puts the time "
              "selection on the <b>child region</b> at the current position (the parent region if there is none). "
              "Repeat on: the click turns repeat off and puts the selection back on the parent region. The position "
              "is the play position, or the edit cursor when stopped. Outside a song, nothing happens."),
        ("h1", "10. Stand-alone actions and shortcuts"),
        ("p", "Six scripts that do not need the window, to bind to a keyboard or MIDI shortcut (footswitch) in the "
              "action list; they skip disabled songs. Pick any shortcuts you like: the ones in this manual are examples."),
        ("table2", [
            ("REABACK_PlayStop", "Same as Play/Stop (lit while playing)."),
            ("REABACK_Stop", "Same as Stop."),
            ("REABACK_Previous / REABACK_Next", "Previous / next song."),
            ("REABACK_LiveLoop", "Same as Live loop (lit when repeat is on)."),
            ("REABACK_LaunchNow", "During a pause: starts the next song at once. When stopped: plays the song at the cursor (after a Stop, that is already the next one). While playing: nothing."),
        ]),
        ("p", "Example: a 4-pedal controller on channel 1: pedal 1 Previous, 2 Play/Stop, 3 Next, 4 Stop."),
        ("h1", "11. Smartphone remote control"),
        ("p", "The <b>REABACK.html</b> page shows the setlist on a phone connected to the same network as the stage "
              "computer, through REAPER's web interface."),
        ("ol", ["Preferences &gt; Control/OSC/web &gt; Add &gt; Web browser interface; note the port.",
                "Keep the REABACK window open in REAPER (it publishes the list).",
                "On the phone, open <font size=8>http://&lt;computer IP address&gt;:&lt;port&gt;/REABACK.html</font>."]),
        ("p", "Normal mode: state (« Playing / loop »), Previous, Play/Stop, Stop, Next, Metronome, Count-in, Launch "
              "now, Smooth seek, Follow and Live loop, the line telling what comes next (big countdown during a pause) "
              "and, under each name, the At end setting or the loop; tap = select, double-tap = play. The <b>Edit</b> "
              "button adds: ▲/▼ arrows to move, Rename, Disable/Enable, Stop / Pause / Continue (Pause asks for the "
              "length) or Loop / number of turns, Apply IDs, Reset order, Export .txt and the sets. "
              "Keep it closed during the show. If the REABACK script is not running, the page says so; basic "
              "transport still works."),
        ("h1", "12. The prompter (tablet)"),
        ("p", "The prompter shows the <b>item notes</b> of three tracks in real time: the one whose name contains "
              "<b>Lyrics</b> (in <b>yellow</b>), <b>Chords</b> (in <b>red</b>) and <b>Comment</b> (in <b>white "
              "italic</b>), for the length of each item. At the top it also shows the name of the current <b>parent "
              "region</b> and, below, the <b>child region</b>. In a note, <b>&lt;br/&gt;</b> (or &lt;br&gt;) marks a line break; the tag is not shown on the tablet."),
        ("draw", "prompter"),
        ("ol", ["Copy <b>Reaback-prompter.html</b> to reaper_www_root (ReaPack does it) and enable the web interface.",
                "Run the <b>Reaback-prompter</b> action (background, no window; run it again to stop it).",
                "On the tablet: <font size=8>http://&lt;IP address&gt;:&lt;port&gt;/Reaback-prompter.html</font>."]),
        ("p", "At the bottom: <b>Lyrics</b>, <b>Chords</b>, <b>Comment</b> buttons to choose what stays on screen, "
              "<b>Next</b> (pale preview of the next item), <b>A-</b> / <b>A+</b> (text size) and full screen; a tap on "
              "the text hides or shows the bar. Two indicators at the top right: <b>PLAY</b> (green), <b>PAUSE</b> "
              "(orange), <b>REC</b> (red) or <b>STOP</b>, and <b>LOOP</b> (blue) when repeat is on. When stopped, the "
              "prompter follows the edit cursor. During a pause between two songs (REABACK window open), the screen "
              "shows « NEXT », the next title and the countdown in big letters."),
        ("h1", "13. Reaback Set up"),
        ("p", "Shortcut window to prepare the session. Each button looks for its action by name, then by ID; hovering "
              "a button shows the action used, and the bottom line tells what was run."),
        ("h2", "Configuration"),
        ("p", "Audio device settings, MIDI devices (inputs, outputs: the same REAPER page), Web control surface, "
              "Project settings, Metronome settings, Routing matrix, Video window, External synchronization settings, "
              "Live preferences (see below)."),
        ("h2", "Session Built"),
        ("table2", [
            ("Project templates / Open project / Save project as...", "The matching REAPER windows."),
            ("Media explorer", "Opens or closes the Media explorer."),
            ("Normalize", "Normalizes the selected items."),
            ("Insert tempo change marker", "Tempo marker at the edit cursor."),
            ("Time selection to selected items", "Time selection on the selected items."),
            ("Region from time selection", "Creates a region over the time selection."),
            ("Lyrics / Chords / Comment item + notes", "Creates an empty item over the time selection, on the track "
                          "whose name contains Lyrics / Chords / Comment, opens its notes, then shifts the time "
                          "selection right by its length: you chain the lines."),
            ("MIDI item + MIDI editor", "Empty MIDI item over the selection, on the selected track, opened in the "
                          "MIDI editor (docked, synced to the arrange view if the action exists)."),
            ("Timecode track", "Track whose name contains Timecode: cleared, no master send, timecode generator over "
                          "the whole project, source properties opened."),
            ("Lock / Unlock items of the region", "Locks or unlocks the items that start in the widest region under "
                          "the edit cursor (even if they end past it); without a region, the time "
                          "selection is used."),
            ("Windows set manager", "REAPER's window sets (screensets) window."),
            ("Create subtitle track", "The notes of the empty items on the Lyrics track become subtitles burnt "
                          "into the video (see below)."),
            ("Subtitle style", "Opens the subtitle Video processor to set their look."),
        ]),
        ("h2", "Live preferences (button 10)"),
        ("p", "Opens a window that applies the <b>REAPER preferences for the stage</b> in one click: open the last "
              "project on startup, create new projects from the <b>ReaBack</b> template (with prompt to save and "
              "project settings opened), Seeking (click on the ruler only, <b>smooth seek</b> to the next marker or "
              "region), audio device kept open when stopped, tiny fade in off, media item buttons and video settings. "
              "At the top, the state of the extensions (ReaImGui, js_ReaScriptAPI, ReaPack, SWS): green when loaded, "
              "red with how to install it otherwise. <b>SWS</b> is required to write the preferences."),
        ("table2", [
            ("Capture my current settings", "On a REAPER already set up for the stage: saves the current values in "
                          "the profile <font size=8>Data/REABACK/live_prefs.txt</font> (copy it to another computer)."),
            ("State", "<b>Live value</b> (green): the setting already has its stage value; <b>Different</b>: Apply "
                          "will change it; <b>Not found: use Learn</b>: the setting was not detected."),
            ("Learn", "Finds a setting that was not detected: Preferences opens; change the setting, Apply, put it "
                          "back to the stage value, Apply, then <b>Done</b>."),
            ("Apply checked settings", "Writes the checked settings. The old values are kept; the ReaBack template "
                          "used is the one of this computer."),
            ("Restore previous values", "Puts back the values from before the last Apply."),
            ("ReaImGui settings", "Settings of the ReaImGui extension, to set by hand: the list is shown and a button "
                          "opens the Preferences page."),
        ]),
        ("p", "REAPER saves its preferences to reaper.ini when it closes."),
        ("h2", "Video subtitles (buttons 17 and 18)"),
        ("p", "The lyrics typed in the notes of the empty items on the <b>Lyrics</b> track (button 9) can be shown "
              "as subtitles on the video, at the same moments as the items."),
        ("ol", ["Click <b>Create subtitle track</b>: the <b>Subtitles</b> track is created at the very top of the "
                "project (top tracks are drawn over the video), with a single <b>Video processor</b> as track FX "
                "holding every subtitle (start, end, text lines).",
                "Click <b>Subtitle style</b> to set the look, once for all subtitles: sliders for size, vertical and "
                "horizontal position, text and background brightness and opacity, background margin and line "
                "spacing. The font (<b>Impact</b> by default) and bold or italic are changed in the first lines of "
                "the code (font=..., fontflags=...), then Ctrl+S.",
                "After editing the lyrics, click <b>Create subtitle track</b> again: only the subtitles are "
                "rewritten, the style and sliders are kept."]),
        ("p", "A note on several lines gives several subtitle lines, centred. The Subtitles track holds an empty "
              "MIDI item over the whole project: it makes sure the track always takes part in the video. Keep the "
              "Subtitles track above the video track."),
        ("h1", "14. Export to B.Beat"),
        ("p", "Section at the bottom of the <b>Reaback Set up</b> window. It prepares everything for the M-Live "
              "<b>B.Beat</b> (and its <b>B.Beat Manager</b> software): no more exporting each track by hand or "
              "syncing the lyrics again. For each checked song (parent region), a folder <font size=8>Export to "
              "BBeat/&lt;SONG&gt;</font> is created next to the .rpp file, then emptied and rebuilt at each export."),
        ("h2", "Preparing the export"),
        ("ol", ["Save the project (the export goes next to the .rpp).",
                "Check the songs in the list (<b>All</b> / <b>None</b>). Each line has <b>Copy title</b> (copies the "
                "name, to paste as the title in the Manager) and <b>Open folder</b>.",
                "Select the tracks to export in REAPER: they show up in the table.",
                "Set the <b>Type</b>, the B.Beat <b>Out</b> and the <b>File name</b> of each track.",
                "Click <b>Export ... song(s) to B.Beat</b>."]),
        ("h2", "Track types"),
        ("table2", [
            ("Audio", "One 24-bit WAV per track, after FX and fader (without the master FX), mono or stereo "
                      "according to Out. Named <font size=8>&lt;Out&gt;-&lt;NAME&gt;-&lt;SONG&gt;.wav</font> "
                      "(e.g. 1-2-KEYS-…): the Manager reads this prefix to assign the output. The master send is "
                      "turned on for the render, then set back."),
            ("MIDI", "All MIDI tracks are merged into one <font size=8>&lt;SONG&gt;.mid</font> (the B.Beat accepts "
                     "only one), channels untouched."),
            ("Video", "Rendered to <font size=8>&lt;SONG&gt;.mp4</font>. By default, the built-in <b>B.Beat "
                      "preset</b>: H.264 10 Mbps, 1920 x 1080, 25 fps (Windows Media encoder), nothing to set. For other "
                      "settings (required on macOS): <b>Render dialog...</b>, an H.264 format, Save, then <b>Capture from "
                      "Render dialog</b>; <b>Use B.Beat preset</b> goes back to the preset."),
            ("PDF", "One chord chart per track: the notes of its items placed in the bars, the parts (nested regions) "
                    "at the start of the lines, the comments of the Comment track in italics. The Manager accepts "
                    "several PDFs (one per instrument)."),
            ("Lyrics", "Lyrics of the Lyrics track in the .mid, read by the B.Beat prompter (item start = line time; "
                       "more than one second of silence = screen cleared). Out <b>MIDI + PDF</b>: also a PDF lyrics "
                       "sheet."),
            ("Skip", "Track not exported."),
        ]),
        ("p", "The prefix of the track names is the starting setting: \"1-2-KEYS\" gives Out 1-2 and the name KEYS. "
              "Outputs 1 to 16 (mono) or pairs 1-2 to 15-16 (stereo); the total must not exceed 16 channels (shown "
              "in red). <b>Reset from track names</b> sets the selected tracks again from their names."),
        ("h2", "Click, templates and import"),
        ("p", "The <b>Click (metronome)</b> line writes a click from the tempo and time signature map (accent on the "
              "first beat), named \"… REAPER\" so it never takes the name of a click track of the session. The "
              "Manager recognizes it automatically (click family). <b>Save as...</b> stores the settings as an "
              "<b>output template</b> shared by all projects; <b>Load</b> applies it to the selected tracks, "
              "matched by name."),
        ("ol", ["In the B.Beat Manager: <b>Create new AUDIO PROJECT</b>, paste the title (Copy title).",
                "<b>Open folder</b>, select all (Ctrl+A) and drag the files (not the folder) onto the grey area, with "
                "\"The file name starts with the output number\" checked.",
                "PDF pages are synced in SCORES (Sync. Next Page)."]),
        ("h1", "15. Icons and FAQ"),
        ("p", "Nine icons (three states: normal, hover, active) are installed in Data/toolbar_icons: right-click a "
              "toolbar &gt; Customize toolbar &gt; Choose icon, then the icon with the same name. Restart REAPER if "
              "they do not show up. Icons light up with the state: REABACK, Set up and prompter windows while they run, "
              "Play/Stop while playing, Live loop when repeat is on."),
        ("qa", [
            ("The window does not open.", "ReaImGui is not installed: install it via ReaPack and restart REAPER."),
            ("Live preferences: Apply is greyed out.", "SWS is not installed: install it and restart REAPER."),
            ("The Count-in button does nothing.", "SWS is not installed or the action does not exist in your version."),
            ("Apply IDs refuses.", "A computed ID exceeds 9999 (red warning): reduce songs or nesting."),
            ("A part is treated as a song.", "It goes beyond its parent or shares its edges: put it strictly inside."),
            ("Next no longer finds a song.", "It is disabled (red, struck through): Alt+click to enable it again."),
            ("The phone page / the prompter show nothing.", "The REABACK / Reaback-prompter script is not running in REAPER."),
            ("The prompter stays empty on an old tablet (only STOP / LOOP show).", "Update to version 1.15: the page works with old browsers (Samsung Internet, old Chrome). Then clear the tablet browser's cache."),
            ("Line breaks of the notes look wrong.", "Update to version 1.3 (the prompter decodes the text correctly there)."),
            ("Export to B.Beat: a stem is silent.", "The track is muted or another track is soloed: a stem renders the track as you hear it."),
            ("Subtitles do not show.", "The Subtitles track must be above the video track, and the Lyrics items must be empty items with notes; click Create subtitle track again after each lyrics change."),
            ("Export to B.Beat: no video.", "No track is set to Video, or (macOS) the Windows Media preset does not exist: capture an H.264 format (Render dialog..., then Capture from Render dialog)."),
        ]),
    ],
}

# ------------------------------------------------------------------ drawings (simplified, not screenshots)
BG = colors.HexColor("#1F2124")
BTN = colors.HexColor("#3A3D42")
ON = colors.HexColor("#3F7FC9")
TXT = colors.HexColor("#E8E8E8")
MUT = colors.HexColor("#9A9A9A")
YEL = colors.HexColor("#FFE600")
RED = colors.HexColor("#FF3B30")
LBLUE = colors.HexColor("#8EC5FF")
GREEN = colors.HexColor("#7CF0A6")


def d_nested():
    W, H = 174 * mm, 36 * mm
    d = Drawing(W, H)
    songs = [("1  Nuit blanche", 0.0, 0.40, True), ("2  Sous le soleil", 0.43, 0.99, True)]
    d.add(Rect(0, 0, W, H, rx=5, ry=5, fillColor=colors.HexColor("#F4F6F8"), strokeColor=colors.HexColor("#C9CED4")))
    for lab, a, b, kids in songs:
        x0, x1 = 6 * mm + a * 160 * mm, 6 * mm + b * 160 * mm
        d.add(Rect(x0, 15 * mm, x1 - x0 - 2, 12 * mm, fillColor=colors.HexColor("#DCE8F6"), strokeColor=ACCENT))
        d.add(String(x0 + 3, 21 * mm, lab, fontName="DVB", fontSize=8, fillColor=DARK))
    sub = [("101", 0.02, 0.16), ("102", 0.17, 0.30), ("201", 0.46, 0.62), ("202", 0.63, 0.78), ("203", 0.79, 0.97)]
    for lab, a, b in sub:
        x0, x1 = 6 * mm + a * 160 * mm, 6 * mm + b * 160 * mm
        d.add(Rect(x0, 5 * mm, x1 - x0, 8 * mm, fillColor=colors.HexColor("#FFF1C2"), strokeColor=colors.HexColor("#C9A227")))
        d.add(String((x0 + x1) / 2, 7.3 * mm, lab, fontName="DV", fontSize=8, fillColor=DARK, textAnchor="middle"))
    d.add(String(6 * mm, H - 4 * mm, "Song", fontName="DVI", fontSize=7, fillColor=GREY))
    return d


def buttons(d, x, y, labels, on=(), h=5 * mm, fs=6.5):
    for lab in labels:
        w = max(8 * mm, len(lab) * fs * 0.62 + 4 * mm)
        d.add(Rect(x, y, w, h, rx=2, ry=2, fillColor=ON if lab in on else BTN, strokeColor=None))
        d.add(String(x + w / 2, y + h / 2 - fs * 0.35, lab, fontName="DV", fontSize=fs, fillColor=TXT,
                     textAnchor="middle"))
        x += w + 1.2 * mm
    return x


def d_window():
    W, H = 174 * mm, 60 * mm
    d = Drawing(W, H)
    d.add(Rect(0, 0, W, H, rx=6, ry=6, fillColor=BG, strokeColor=None))
    buttons(d, 6 * mm, H - 11 * mm, ["Previous", "Play/Stop", "Stop", "Next"], h=7 * mm, fs=8)
    buttons(d, 6 * mm, H - 18 * mm, ["Metronome", "Count-in", "Smooth seek", "Live loop", "Launch now", "Zoom all"],
            on=("Smooth seek",))
    cols = [("ID", 6), ("Name", 22), ("At end", 70), ("Duration", 128), ("New ID", 152)]
    y = H - 27 * mm
    for lab, x in cols:
        d.add(String(x * mm, y, lab, fontName="DVB", fontSize=7, fillColor=MUT))
    d.add(Line(6 * mm, y - 2, W - 6 * mm, y - 2, strokeColor=colors.HexColor("#45474C"), strokeWidth=0.6))
    rows = [("1", "Nuit blanche", "Pause  [ 5 ] s", "03:42", "1", TXT, "DV"),
            ("2", "Sous le soleil  (3 nested)", "Continue", "04:05", "2", LBLUE, "DV"),
            ("201", "    Refrain", "[x] Loop   Until released", "00:32", "201", TXT, "DV"),
            ("3", "Dernière danse", "Stop", "03:18", "3", YEL, "DVB"),
            ("OFF", "Interlude", "-", "—", "", RED, "DVI"),
            ("4", "Rappel", "Stop (last song)", "03:55", "4", GREEN, "DVI")]
    for k, (i, n, c, du, nw, col, f) in enumerate(rows):
        yy = y - 11 - k * 9
        d.add(String(6 * mm, yy, i, fontName="DV", fontSize=7.5, fillColor=MUT))
        d.add(String(22 * mm, yy, n, fontName=f, fontSize=8 if col != YEL else 9, fillColor=col))
        d.add(String(70 * mm, yy, c, fontName="DV", fontSize=7.5, fillColor=MUT))
        d.add(String(128 * mm, yy, du, fontName="DV", fontSize=7.5, fillColor=TXT))
        d.add(String(152 * mm, yy, nw, fontName="DV", fontSize=7.5, fillColor=colors.HexColor("#FF9F0A") if nw == "3" else TXT))
        if col == RED:
            d.add(Line(22 * mm, yy + 2.5, 40 * mm, yy + 2.5, strokeColor=RED, strokeWidth=0.8))
    buttons(d, 6 * mm, 3 * mm, ["Apply IDs", "Reset order", "Export .txt", "Save set", "Load", "Delete set"], h=5 * mm)
    return d


def d_prompter():
    W, H = 120 * mm, 62 * mm
    d = Drawing(W, H)
    d.add(Rect(0, 0, W, H, rx=6, ry=6, fillColor=colors.black, strokeColor=colors.HexColor("#45474C")))
    d.add(String(W / 2, H - 9 * mm, "Sous le soleil", fontName="DVB", fontSize=8, fillColor=colors.white, textAnchor="middle"))
    d.add(String(W / 2, H - 14 * mm, "Refrain", fontName="DV", fontSize=6.5, fillColor=LBLUE, textAnchor="middle"))
    d.add(String(W / 2, H - 22 * mm, "Am        F        C        G", fontName="DVB", fontSize=9, fillColor=RED, textAnchor="middle"))
    d.add(String(W / 2, H - 32 * mm, "Dansons sous le soleil", fontName="DVB", fontSize=13, fillColor=YEL, textAnchor="middle"))
    d.add(String(W / 2, H - 40 * mm, "jusqu'au bout de la nuit", fontName="DVB", fontSize=13, fillColor=YEL, textAnchor="middle"))
    d.add(String(W / 2, H - 49 * mm, "stop net sur le dernier accord", fontName="DVI", fontSize=7.5, fillColor=colors.white, textAnchor="middle"))
    d.add(Rect(W - 30 * mm, H - 6 * mm, 11 * mm, 4 * mm, rx=2, ry=2, fillColor=colors.HexColor("#34C759"), strokeColor=None))
    d.add(String(W - 24.5 * mm, H - 5 * mm, "PLAY", fontName="DVB", fontSize=5.5, fillColor=colors.black, textAnchor="middle"))
    d.add(Rect(W - 17 * mm, H - 6 * mm, 11 * mm, 4 * mm, rx=2, ry=2, fillColor=colors.HexColor("#5AC8FA"), strokeColor=None))
    d.add(String(W - 11.5 * mm, H - 5 * mm, "LOOP", fontName="DVB", fontSize=5.5, fillColor=colors.black, textAnchor="middle"))
    buttons(d, 6 * mm, 2 * mm, ["Lyrics", "Chords", "Comment", "Next", "A-", "A+"], on=("Lyrics", "Chords", "Comment"), h=4.5 * mm, fs=6)
    return d


DRAW = {"nested": d_nested, "window": d_window, "prompter": d_prompter}


# ------------------------------------------------------------------ document
class Doc(BaseDocTemplate):
    def __init__(self, fn, lang):
        super().__init__(fn, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=18 * mm,
                         bottomMargin=18 * mm, title=NAME + " " + VERSION, author="ReNo Mellow")
        self.lang = lang
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="f")
        self.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=self.footer)])

    def footer(self, c, doc):
        if doc.page == 1:
            return
        t = T[self.lang]
        c.saveState()
        c.setFont("DV", 8)
        c.setFillColor(GREY)
        c.drawString(18 * mm, 10 * mm, "%s %s — %s" % (NAME, VERSION, t["footer"]))
        c.drawRightString(A4[0] - 18 * mm, 10 * mm, "%s %d" % (t["page"], doc.page))
        c.restoreState()

    def afterFlowable(self, f):
        if isinstance(f, Paragraph) and f.style.name == "h1":
            self.notify("TOCEntry", (0, f.getPlainText(), self.page))


def table(rows, head, w1=48):
    data = [[Paragraph(head[0], S["cellb"]), Paragraph(head[1], S["cellb"])]]
    for a, b in rows:
        data.append([Paragraph(a, S["cellb"]), Paragraph(b, S["cell"])])
    t = Table(data, colWidths=[w1 * mm, (174 - w1) * mm], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), LIGHT),
        ("LINEBELOW", (0, 0), (-1, 0), 0.8, ACCENT),
        ("LINEBELOW", (0, 1), (-1, -1), 0.3, colors.HexColor("#D5D9DD")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def render(item, lang):
    t = T[lang]
    kind, val = item
    if kind == "p":
        return [Paragraph(val, S["p"])]
    if kind in ("ol", "ul"):
        items = [ListItem(Paragraph(x, S["p"]), leftIndent=14) for x in val]
        return [ListFlowable(items, bulletType="1" if kind == "ol" else "bullet", start="1" if kind == "ol" else None,
                             bulletFontName="DV", bulletFontSize=9, leftIndent=14)]
    if kind == "table2":
        return [table(val, t["head2"], 58), Spacer(1, 4)]
    if kind == "table_g":
        return [table(val, t["head_g"]), Spacer(1, 4)]
    if kind == "table_b":
        return [table(val, t["head_b"], 52), Spacer(1, 4)]
    if kind == "qa":
        return [KeepTogether([Paragraph("<b>%s</b>" % q, S["p"]), Paragraph(a, S["p"])]) for q, a in val]
    if kind == "draw":
        return [KeepTogether([DRAW[val](), Paragraph(t["cap"], S["cap"])])]
    return []


def build(lang, out):
    t = T[lang]
    doc = Doc(os.path.join(out, t["file"]), lang)
    story = [Spacer(1, 40 * mm), Paragraph(NAME, S["title"]), Spacer(1, 6 * mm), Paragraph(t["sub"], S["sub"]),
             Spacer(1, 4 * mm), Paragraph("%s — version %s" % (t["manual"], VERSION), S["sub"]),
             Spacer(1, 8 * mm), Image(os.path.join(HERE, "REABACK_icon.png"), width=22 * mm, height=22 * mm),
             Spacer(1, 8 * mm), Paragraph(t["other"], S["center"]), Spacer(1, 3 * mm),
             Paragraph('<link href="%s" color="blue">%s</link>' % (URL_REPO, URL_REPO), S["center"]),
             Spacer(1, 14 * mm), Paragraph(t["toc"], S["h2"])]
    toc = TableOfContents()
    toc.levelStyles = [S["toc1"]]
    story += [toc, PageBreak()]
    body = t["body"]
    i = 0
    while i < len(body):
        item = body[i]
        if item[0] in ("h1", "h2"):
            head = Paragraph(item[1], S[item[0]])
            if i + 1 < len(body) and body[i + 1][0] in ("draw", "p", "table_b", "table2", "table_g"):
                story.append(KeepTogether([head] + render(body[i + 1], lang)))
                i += 2
                continue
            story.append(head)
        else:
            story += render(item, lang)
        i += 1
    doc.multiBuild(story)
    return os.path.join(out, t["file"])


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
    for lg in ("fr", "en"):
        print(build(lg, out))
