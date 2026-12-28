# Generates the Board Buddy user manual, French and English
# (scripts/BoardBuddy/BoardBuddy_manuel_FR.pdf and BoardBuddy_manual_EN.pdf).
# Usage: python3 make_manual.py [output folder]
import os
import sys

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Circle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table,
                                TableStyle, KeepTogether, PageBreak, ListFlowable, ListItem, Image)
from reportlab.platypus.tableofcontents import TableOfContents

VERSION = "1.4"
NAME = "ReNo Mellow - Board Buddy"
FOLDER = "BoardBuddy"
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://github.com/renothestraws/reno-mellow-manuals/raw/main/scripts/BoardBuddy/"
URL_FR = BASE + "BoardBuddy_manuel_FR.pdf"
URL_EN = BASE + "BoardBuddy_manual_EN.pdf"
URL_INDEX = "https://raw.githubusercontent.com/renothestraws/reno-mellow-script/main/index.xml"
URL_PKG = "https://github.com/renothestraws/reno-mellow-script/raw/main/packages/ReNo_Mellow_Board_Buddy.ReaperPkg"
URL_REPO = "https://github.com/renothestraws/reno-mellow-script"

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DV", FONT_DIR + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", FONT_DIR + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DVI", FONT_DIR + "DejaVuSans-Oblique.ttf"))
pdfmetrics.registerFont(TTFont("DVBI", FONT_DIR + "DejaVuSans-BoldOblique.ttf"))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DVB", italic="DVI", boldItalic="DVBI")

ACCENT = colors.HexColor("#1E9E70")
DARK = colors.HexColor("#2B2D31")
GREY = colors.HexColor("#6B6F76")
LIGHT = colors.HexColor("#E8F5EF")

S = {
    "title": ParagraphStyle("title", fontName="DVB", fontSize=26, leading=32, alignment=TA_CENTER, textColor=DARK),
    "sub": ParagraphStyle("sub", fontName="DV", fontSize=13, leading=18, alignment=TA_CENTER, textColor=GREY),
    "center": ParagraphStyle("center", fontName="DV", fontSize=10, leading=14, alignment=TA_CENTER),
    "h1": ParagraphStyle("h1", fontName="DVB", fontSize=15, leading=19, spaceBefore=10, spaceAfter=6, textColor=ACCENT),
    "h2": ParagraphStyle("h2", fontName="DVB", fontSize=11.5, leading=15, spaceBefore=7, spaceAfter=3, textColor=DARK,
                         keepWithNext=1),
    "p": ParagraphStyle("p", fontName="DV", fontSize=10, leading=14, spaceAfter=5),
    "cell": ParagraphStyle("cell", fontName="DV", fontSize=9, leading=12),
    "cellb": ParagraphStyle("cellb", fontName="DVB", fontSize=9, leading=12),
    "cap": ParagraphStyle("cap", fontName="DVI", fontSize=8.5, leading=11, alignment=TA_CENTER, textColor=GREY,
                          spaceAfter=6),
    "toc1": ParagraphStyle("toc1", fontName="DV", fontSize=10.5, leading=16, leftIndent=8),
}

ACTIONS = ["Knob 01 ... Knob 16", "Switch 01 ... Switch 08", "AB button", "Toggle page AB", "Toggle Track Global"]

# ------------------------------------------------------------------ texts
T = {}
T["fr"] = {
    "file": "BoardBuddy_manuel_FR.pdf",
    "sub": "Ton pedal board ou ton channel strip, piste par piste",
    "manual": "Manuel d'utilisation",
    "other": 'English version: <link href="%s" color="blue">%s</link>' % (URL_EN, "BoardBuddy_manual_EN.pdf"),
    "toc": "Sommaire",
    "footer": "manuel",
    "page": "page",
    "cap": "Schéma simplifié",
    "cap_w": "Rendu du code du script : disposition Wide",
    "cap_a": "Rendu du code du script : la grille Arrange blocks",
    "cap_m": "Rendu du code du script : accordeur, ReaComp, RMdelta et RMprobe",
    "head2": ("Élément", "Effet"),
    "head_g": ("Geste", "Effet"),
    "body": [
        ("h1", "1. Principe"),
        ("p", "Board Buddy affiche, pour la <b>dernière piste touchée</b>, un <b>board</b> de 16 potards et 8 switches "
              "au look des plug-ins RM. Chaque potard ou switch pilote le paramètre d'un plug-in que tu as choisi : tu "
              "construis ainsi ton propre <b>channel strip</b> ou ton <b>pedal board</b>, différent sur chaque piste."),
        ("p", "Chaque board a deux <b>pages</b> (A et B), soit 32 potards et 16 switches par piste. Quand aucune piste "
              "n'est touchée, ou avec le bouton GLOBAL, Board Buddy affiche le <b>board global</b>, commun à tous les "
              "projets : il pilote les effets du master, la chaîne de monitoring et des actions REAPER."),
        ("p", "Le nombre de contrôles est fixe pour une bonne raison : 24 <b>actions isolées</b> (Knob 01 à 16, Switch "
              "01 à 08) se branchent une fois pour toutes sur un contrôleur MIDI ou sur le clavier. Le même potard "
              "physique règle alors le potard 1 de la piste sur laquelle tu travailles. Un <b>Display</b> flottant et une "
              "<b>page web</b> pour téléphone ou tablette complètent l'ensemble."),
        ("h1", "2. Installation"),
        ("p", "<b>Prérequis :</b> REAPER et l'extension <b>ReaImGui</b> (Extensions &gt; ReaPack &gt; Browse "
              "packages &gt; ReaImGui, dans ReaTeam Extensions), puis redémarrer REAPER. L'extension SWS est conseillée."),
        ("h2", "Avec ReaPack (recommandé, mises à jour automatiques)"),
        ("ol", ["Extensions &gt; ReaPack &gt; Import repositories, puis coller l'adresse :<br/>"
                "<font size=8>%s</font>" % URL_INDEX,
                "Extensions &gt; ReaPack &gt; Browse packages, chercher « Board Buddy », clic droit &gt; Install, "
                "puis Apply.",
                "Les mises à jour : Extensions &gt; ReaPack &gt; Synchronize packages."]),
        ("h2", "Avec le paquet .ReaperPkg (REAPER 7.86 et plus)"),
        ("p", "Télécharger le paquet :<br/><font size=8>%s</font><br/>puis le glisser dans REAPER. Toutes les actions, "
              "la page web et l'icône de barre d'outils sont installées. Pas de mise à jour automatique." % URL_PKG),
        ("h2", "Installation manuelle"),
        ("p", "Copier le dossier <b>BoardBuddy</b> dans le dossier Scripts de REAPER, puis charger dans la liste "
              "d'actions <b>ReNo Mellow - Board Buddy.lua</b>, le Display et les actions Knob / Switch voulues. Copier "
              "<b>BoardBuddy.html</b> dans le dossier reaper_www_root et l'icône dans Data/toolbar_icons."),
        ("h1", "3. Premiers pas"),
        ("ol", ["Ajoute un plug-in sur une piste (un RM1176 par exemple) et clique sur cette piste.",
                "Lance l'action <b>ReNo Mellow - Board Buddy</b> (icône <b>ReNo_BoardBuddy</b>, allumée tant que la "
                "fenêtre est ouverte). Le nom de la piste s'affiche en haut et les 24 slots sont gris : le board est vide.",
                "Dans le plug-in, bouge le paramètre voulu (Input, par exemple), puis <b>double-clique</b> sur le slot K01 : "
                "le potard prend ce paramètre, son nom et sa valeur.",
                "Fais de même pour d'autres paramètres ; pour un switch, double-clique sur un slot S01 à S08 après avoir "
                "touché un bouton du plug-in.",
                "Clique sur une autre piste : Board Buddy affiche son board à elle. Reviens : ton board est toujours là."]),
        ("h1", "4. La fenêtre Board Buddy"),
        ("draw", "board"),
        ("p", "En haut : la couleur et le nom de la piste suivie (ou GLOBAL BOARD), les pages <b>A / B</b>, les boutons "
              "<b>TRACK / GLOBAL</b>, le menu <b>Board</b> et les réglages (« ... »). Une ligne d'aide rappelle les gestes "
              "et signale le pickup d'un potard MIDI."),
        ("h2", "Ranger la fenêtre : les blocs"),
        ("p", "Les contrôles sont rangés en 8 <b>blocs de 4</b> : Knobs 1A (K01-04), 1B (K05-08), 2A (K09-12), 2B (K13-16), "
              "Switches 1 (S01-04), Switches 2 (S05-08), Meters 1 et Meters 2. Le bouton <b>Blocks</b> permet d'afficher ou de "
              "cacher chacun d'eux ; un bloc caché garde ses réglages et ses actions MIDI fonctionnent toujours."),
        ("p", "<b>Arrange blocks...</b> ouvre une grille : glisse un bloc vers une place libre, ou sur un autre bloc pour les échanger. "
              "Le petit interrupteur de chaque bloc l'affiche ou le cache. <b>Done</b> revient au board."),
        ("draw", "arrange"),
        ("table2", [
            ("Rows of 8", "La disposition classique : afficheurs, K01-08, K09-16, switches."),
            ("Wide", "Deux lignes : K01-08, K09-16, switches, afficheurs. Idéal dans un docker en bas de l'écran."),
            ("Column", "Une seule colonne, pour un docker sur le côté."),
        ]),
        ("draw", "wide"),
        ("p", "La disposition est la même pour toutes les pistes et les deux pages. Les numéros ne changent jamais : K05 reste K05, où "
              "que soit son bloc. Dans un docker étroit, les cases se resserrent, puis la taille diminue, pour que tout tienne en largeur."),
        ("h2", "Assigner un slot"),
        ("table2", [
            ("Double-clic sur un slot vide", "Assigne le dernier paramètre touché (sur la piste suivie ; sur le board "
                                             "global : un effet du master ou de la chaîne de monitoring)."),
            ("Clic droit > Assign last touched", "Même chose, pour un slot déjà rempli."),
            ("Clic droit > Assign parameter", "Liste des effets, puis de leurs paramètres."),
            ("Clic droit > FX bypass", "Switch : met un effet en bypass ou le réactive. La LED est allumée quand l'effet est actif."),
            ("Clic droit > Pick action...", "Switch : lance une action REAPER (la liste d'actions s'ouvre ; choisir puis "
                                            "Select). Type action ID... : saisir l'identifiant (40044, _RS1234...)."),
            ("Mode (switch)", "Toggle (on / off), Cycle (valeur suivante d'un sélecteur à crans) ou Momentary (actif "
                              "tant qu'on appuie)."),
            ("Rename / Type value / Show FX / Clear slot", "Renommer, saisir une valeur, ouvrir le plug-in, vider le slot."),
        ]),
        ("h2", "Jouer avec les contrôles"),
        ("table_g", [
            ("Glisser un potard", "Vers le haut / le bas. Shift : réglage fin."),
            ("Molette sur un potard", "Un pas (réglable : Fine, Normal, Coarse ; les paramètres à crans avancent d'un cran)."),
            ("Double-clic ou Ctrl+clic", "Saisir une valeur au clavier (ex. -12 pour -12 dB)."),
            ("Clic sur un switch", "Appuie sur le switch ; maintenu pour un switch momentané."),
        ]),
        ("h2", "Le menu Board"),
        ("table2", [
            ("Save board + FX chain...", "Sauve le board et la chaîne d'effets de la piste sous un nom."),
            ("Save board only...", "Sauve seulement le board ; au chargement, il retrouve les effets déjà présents sur "
                                   "la piste par le nom du plug-in."),
            ("Load board", "Charge un board sauvé sur la piste suivie et les autres pistes sélectionnées. Un board sauvé "
                           "avec sa FX chain <b>remplace</b> les effets de ces pistes (confirmation, Ctrl+Z possible)."),
            ("Delete saved board / Open boards folder", "Gérer les boards sauvés (Data/ReNo_BoardBuddy/boards)."),
            ("Copy / Paste board", "Copier le board, le coller sur une autre piste (et les pistes sélectionnées)."),
            ("Copy page / Clear page / Clear board", "Copier la page A vers B (ou l'inverse), vider une page ou le board."),
            ("Clear the meter row", "Vide la rangée d'afficheurs."),
        ]),
        ("p", "Le board d'une piste est enregistré <b>dans la piste</b> : il suit le projet, les project templates et "
              "les track templates. Le board global est rangé dans les réglages de REAPER. Un board sauvé peut aussi être appliqué par "
              "<b>Strip Buddy</b> (colonne Board de son onglet Setup)."),
        ("h1", "5. La rangée d'afficheurs"),
        ("p", "Une rangée de 8 cases (les blocs Meters 1 et Meters 2) montre ce que mesurent tes plug-ins : gain, spectre, VU-mètre, "
              "accordeur, réduction de gain, niveau. Elle ne prend la place d'aucun potard, elle est la même sur les pages A et B, "
              "et elle est enregistrée avec le board. Le bouton <b>Blocks</b>, en haut, affiche ou cache ses deux blocs."),
        ("draw", "meters"),
        ("table2", [
            ("RMdelta (instance OUT)", "Le gain ajouté ou retiré par les effets placés entre IN et OUT : aiguille (Needle), "
                                       "barre (Bar) ou historique (History)."),
            ("RMprobe", "Spectre (Spectrum), VU-mètre (VU meter) ou crêtes (Peak), avec la vue, le plafond et le RANGE réglés dans la sonde."),
            ("RMguitartuner 1.1 ou plus", "La note et l'écart en cents. Avec une version plus ancienne, l'afficheur demande la mise à jour."),
            ("Réduction de gain", "Pour ReaComp et les plug-ins qui transmettent leur réduction de gain à REAPER. Pour les autres, utiliser RMdelta."),
            ("Niveau", "Le niveau de crête de la piste (du master pour le board global)."),
        ]),
        ("table_g", [
            ("Double-clic sur une case vide", "Ajoute le prochain afficheur trouvé sur la piste."),
            ("Clic droit > Fill the row automatically", "Ajoute tout ce qui est trouvé, tant qu'il reste de la place."),
            ("Clic droit > Assign meter", "Choisir l'afficheur dans la liste."),
            ("Clic droit > Style / Width", "Changer l'aspect, et la largeur. Un afficheur peut s'étendre sur les deux blocs "
                                         "s'ils sont côte à côte, ou prendre les deux (4 x 2) si Meters 2 est juste sous Meters 1."),
            ("Clic droit > Rename / Clear meter", "Changer le nom, ou vider la case."),
            ("Double-clic sur un afficheur", "Ouvre le plug-in."),
        ]),
        ("p", "RMdelta, RMprobe et RMguitartuner sont des plug-ins gratuits du dépôt ReNo Mellow. Le <b>Display</b> montre aussi "
              "ces afficheurs en petit (clic droit &gt; Meters pour les masquer). La page web ne les montre pas."),
        ("h1", "6. Le board global"),
        ("p", "Le board global s'affiche quand aucune piste n'est touchée, ou quand tu cliques sur <b>GLOBAL</b> (il reste "
              "alors affiché jusqu'à un clic sur TRACK). Ses potards et switches peuvent piloter :"),
        ("ul", ["les paramètres et le bypass des <b>effets du master</b> ;",
                "les paramètres et le bypass de la <b>chaîne de monitoring</b> (marqués « (monitoring) » dans les menus) ;",
                "des <b>actions REAPER</b> : une action par switch, et pour un potard deux actions, une quand on tourne "
                "à droite, une quand on tourne à gauche (zoom, défilement, volume par pas...)."]),
        ("p", "Le board global est commun à tous les projets. Si le master d'un autre projet contient les mêmes "
              "plug-ins, Board Buddy les retrouve par leur nom."),
        ("h1", "7. Contrôleur MIDI et clavier"),
        ("p", "Dans la liste d'actions (Actions &gt; Show action list), associe les actions <b>ReNo Mellow - Board Buddy - "
              "Knob 01</b> à <b>16</b> aux potards de ton contrôleur et <b>Switch 01</b> à <b>08</b> à ses boutons "
              "(Add &gt; bouger le contrôle). Ces actions agissent sur le board affiché, et <b>seulement si la fenêtre "
              "Board Buddy ou son Display est ouvert</b>."),
        ("table2", [
            ("CC absolu (7 ou 14 bits)", "Le potard prend la valeur. Avec le <b>pickup</b> (activé par défaut), il ne "
                                          "bouge le paramètre qu'après avoir rejoint sa valeur : pas de saut en changeant de piste."),
            ("Encodeur relatif", "Un pas par cran. Si le sens est inversé : réglage « Reverse encoders »."),
            ("Bouton note ou CC", "Appui = 127, relâchement = 0 : un switch momentané suit le bouton."),
            ("Raccourci clavier", "Un potard avance d'un pas ; un switch est appuyé."),
            ("AB button", "Suit le réglage « A/B button » : change de page, ou passe du board de la piste au board global."),
            ("Toggle page AB / Toggle Track Global", "Les deux fonctions, chacune sur sa propre action."),
        ]),
        ("h1", "8. Le Display"),
        ("p", "L'action <b>ReNo Mellow - Board Buddy - Display</b> ouvre une petite fenêtre flottante, à placer où tu veux : "
              "nom de la piste, page, board piste ou global, dernier contrôle bougé et, en vue Full, 24 mini indicateurs. "
              "Tant que le Display est ouvert, les actions MIDI fonctionnent, même fenêtre fermée."),
        ("draw", "display"),
        ("table_g", [
            ("Clic sur A / B", "Change de page."),
            ("Clic sur TRK / GLB", "Board de la piste ou board global."),
            ("Clic sur un mini potard ou une LED", "Le sélectionne (souligné)."),
            ("Molette", "Règle le potard sélectionné, ou appuie sur le switch sélectionné."),
            ("Double-clic sur une LED", "Appuie sur le switch."),
            ("Double-clic ailleurs", "Ouvre la fenêtre Board Buddy."),
            ("Clic droit", "Menu : vue Full / Compact, disposition verticale, Dock in REAPER docker, fermer."),
            ("Glisser", "Déplacer le Display. Relancer son action le ferme."),
        ]),
        ("p", "Le Display se rouvre à sa place au démarrage de REAPER s'il était ouvert (option dans les réglages)."),
        ("h1", "9. Contrôle web"),
        ("p", "La page <b>BoardBuddy.html</b> affiche le board sur un téléphone ou une tablette : nom de la piste, A / B, "
              "TRK / GLB, les 16 potards et les 8 switches."),
        ("ol", ["Dans REAPER : Preferences &gt; Control/OSC/web &gt; Add &gt; <b>Web browser interface</b>. Note le port.",
                "Sur le téléphone, connecté au même réseau Wi-Fi : ouvre "
                "<b>http://&lt;adresse IP de l'ordinateur&gt;:&lt;port&gt;/BoardBuddy.html</b>.",
                "Glisse un doigt sur un potard (deux doigts : réglage fin) ; touche un switch (maintiens-le pour un switch momentané)."]),
        ("draw", "web"),
        ("p", "Le point vert indique que Board Buddy répond. Comme le MIDI, la page ne fonctionne que si la fenêtre ou "
              "le Display est ouvert."),
        ("h1", "10. Réglages"),
        ("table2", [
            ("A/B button", "Ce que font l'action AB button : Pages A / B ou Track / Global."),
            ("Colour / Size", "Couleur verte ou orange, taille 75 à 200 % (fenêtre et Display)."),
            ("Pickup", "Soft takeover des potards MIDI absolus."),
            ("Encoder / wheel step / Reverse encoders", "Pas des encodeurs et de la molette ; sens des encodeurs."),
            ("Display", "Vue Full ou Compact, disposition horizontale ou verticale, réouverture au démarrage, ouvrir / fermer."),
            ("Dock in REAPER docker", "Range la fenêtre dans un docker de REAPER."),
            ("Arrange blocks...", "Ouvre la grille des blocs (voir § 4)."),
            ("Meters in the Display", "Affiche ou masque les afficheurs dans le Display."),
        ]),
        ("h1", "11. Les actions"),
        ("table2", [
            ("ReNo Mellow - Board Buddy", "Fenêtre principale (relancer = fermer)."),
            ("... - Display", "Ouvre ou ferme le Display."),
            ("... - Knob 01 à Knob 16", "Potards du board affiché (MIDI CC absolu, 14 bits, relatif, molette, clavier)."),
            ("... - Switch 01 à Switch 08", "Switches du board affiché (bouton note ou CC, clavier)."),
            ("... - AB button / Toggle page AB / Toggle Track Global", "Pages et board piste / global."),
        ]),
        ("p", "Les raccourcis et contrôles sont à choisir librement : ceux de ce manuel sont des exemples."),
        ("h1", "12. Questions fréquentes"),
        ("qa", [
            ("Mon contrôleur ne fait rien.",
             "La fenêtre Board Buddy ou son Display doit être ouvert. Vérifie aussi que l'action Knob / Switch est bien "
             "associée au contrôle dans la liste d'actions."),
            ("Le potard MIDI ne bouge pas le paramètre.",
             "C'est le pickup : passe par la valeur actuelle du paramètre (indiquée sous la fenêtre), ou désactive le pickup."),
            ("Un slot affiche « FX not found ».",
             "L'effet a été supprimé ou remplacé. Réassigne le slot ou remets l'effet."),
            ("Le board global ne marche plus dans un autre projet.",
             "Ses effets du master sont retrouvés par leur nom : le master de ce projet doit contenir les mêmes plug-ins."),
            ("La page web reste rouge.",
             "Vérifie l'adresse IP et le port, que le téléphone est sur le même réseau, et que Board Buddy ou son Display est ouvert."),
        ]),
    ],
}

T["en"] = {
    "file": "BoardBuddy_manual_EN.pdf",
    "sub": "Your pedal board or channel strip, track by track",
    "manual": "User manual",
    "other": 'Version française : <link href="%s" color="blue">%s</link>' % (URL_FR, "BoardBuddy_manuel_FR.pdf"),
    "toc": "Contents",
    "footer": "manual",
    "page": "page",
    "cap": "Simplified drawing",
    "cap_w": "Rendered from the script code: Wide layout",
    "cap_a": "Rendered from the script code: the Arrange blocks grid",
    "cap_m": "Rendered from the script code: tuner, ReaComp, RMdelta and RMprobe",
    "head2": ("Item", "Effect"),
    "head_g": ("Gesture", "Effect"),
    "body": [
        ("h1", "1. What it does"),
        ("p", "Board Buddy shows, for the <b>last touched track</b>, a <b>board</b> of 16 knobs and 8 switches with the "
              "look of the RM plug-ins. Each knob or switch drives a plug-in parameter you chose: you build your own "
              "<b>channel strip</b> or <b>pedal board</b>, different on every track."),
        ("p", "Each board has two <b>pages</b> (A and B): 32 knobs and 16 switches per track. When no track is touched, "
              "or with the GLOBAL button, Board Buddy shows the <b>global board</b>, shared by all projects: it drives the "
              "master FX, the monitoring FX chain and REAPER actions."),
        ("p", "The number of controls is fixed for a good reason: 24 <b>isolated actions</b> (Knob 01 to 16, Switch 01 to "
              "08) are mapped once and for all to a MIDI controller or to keys. The same hardware knob then sets knob 1 "
              "of the track you are working on. A floating <b>Display</b> and a <b>web page</b> for phone or tablet "
              "complete the set."),
        ("h1", "2. Installation"),
        ("p", "<b>Requirements:</b> REAPER and the <b>ReaImGui</b> extension (Extensions &gt; ReaPack &gt; Browse "
              "packages &gt; ReaImGui, in ReaTeam Extensions), then restart REAPER. SWS is recommended."),
        ("h2", "With ReaPack (recommended, automatic updates)"),
        ("ol", ["Extensions &gt; ReaPack &gt; Import repositories, then paste the address:<br/>"
                "<font size=8>%s</font>" % URL_INDEX,
                "Extensions &gt; ReaPack &gt; Browse packages, search « Board Buddy », right-click &gt; Install, "
                "then Apply.",
                "Updates: Extensions &gt; ReaPack &gt; Synchronize packages."]),
        ("h2", "With the .ReaperPkg package (REAPER 7.86 and later)"),
        ("p", "Download the package:<br/><font size=8>%s</font><br/>then drag it into REAPER. All actions, the web page "
              "and the toolbar icon are installed. No automatic updates." % URL_PKG),
        ("h2", "Manual installation"),
        ("p", "Copy the <b>BoardBuddy</b> folder into REAPER's Scripts folder, then load <b>ReNo Mellow - Board "
              "Buddy.lua</b>, the Display and the Knob / Switch actions you need in the action list. Copy "
              "<b>BoardBuddy.html</b> into reaper_www_root and the icon into Data/toolbar_icons."),
        ("h1", "3. First steps"),
        ("ol", ["Add a plug-in to a track (an RM1176 for example) and click that track.",
                "Run the action <b>ReNo Mellow - Board Buddy</b> (icon <b>ReNo_BoardBuddy</b>, lit while the window is "
                "open). The track name shows at the top and the 24 slots are grey: the board is empty.",
                "In the plug-in, move the parameter you want (Input, for example), then <b>double-click</b> slot K01: the "
                "knob takes that parameter, its name and value.",
                "Do the same for other parameters; for a switch, double-click a slot S01 to S08 after touching a button "
                "of the plug-in.",
                "Click another track: Board Buddy shows that track's board. Come back: your board is still there."]),
        ("h1", "4. The Board Buddy window"),
        ("draw", "board"),
        ("p", "At the top: the colour and name of the track followed (or GLOBAL BOARD), pages <b>A / B</b>, "
              "<b>TRACK / GLOBAL</b> buttons, the <b>Board</b> menu and the settings (« ... »). A help line recalls the "
              "gestures and shows when a MIDI knob is waiting to pick up."),
        ("h2", "Arranging the window: the blocks"),
        ("p", "The controls are grouped in 8 <b>blocks of 4</b>: Knobs 1A (K01-04), 1B (K05-08), 2A (K09-12), 2B (K13-16), Switches 1 "
              "(S01-04), Switches 2 (S05-08), Meters 1 and Meters 2. The <b>Blocks</b> button shows or hides each of them; a hidden "
              "block keeps its settings and its MIDI actions still work."),
        ("p", "<b>Arrange blocks...</b> opens a grid: drag a block to a free place, or onto another block to swap them. The small switch "
              "on each block shows or hides it. <b>Done</b> goes back to the board."),
        ("draw", "arrange"),
        ("table2", [
            ("Rows of 8", "The classic layout: meters, K01-08, K09-16, switches."),
            ("Wide", "Two lines: K01-08, K09-16, switches, meters. Ideal in a docker at the bottom of the screen."),
            ("Column", "A single column, for a docker on the side."),
        ]),
        ("draw", "wide"),
        ("p", "The layout is the same for all tracks and both pages. The numbers never change: K05 stays K05, wherever its block is. In a "
              "narrow docker the cells get narrower, then the size goes down, so that everything fits in width."),
        ("h2", "Assigning a slot"),
        ("table2", [
            ("Double-click an empty slot", "Assigns the last touched parameter (on the track followed; on the global "
                                           "board: a master or monitoring FX)."),
            ("Right-click > Assign last touched", "Same, for a slot already in use."),
            ("Right-click > Assign parameter", "List of the FX, then of their parameters."),
            ("Right-click > FX bypass", "Switch: bypasses an FX or turns it back on. The LED is lit when the FX is active."),
            ("Right-click > Pick action...", "Switch: runs a REAPER action (the action list opens; pick it then Select). "
                                             "Type action ID...: type the ID (40044, _RS1234...)."),
            ("Mode (switch)", "Toggle (on / off), Cycle (next value of a stepped selector) or Momentary (on while held)."),
            ("Rename / Type value / Show FX / Clear slot", "Rename, type a value, open the plug-in, empty the slot."),
        ]),
        ("h2", "Playing with the controls"),
        ("table_g", [
            ("Drag a knob", "Up / down. Shift: fine."),
            ("Wheel over a knob", "One step (Fine, Normal, Coarse; stepped parameters move one step)."),
            ("Double-click or Ctrl+click", "Type a value (e.g. -12 for -12 dB)."),
            ("Click a switch", "Presses the switch; hold it for a momentary switch."),
        ]),
        ("h2", "The Board menu"),
        ("table2", [
            ("Save board + FX chain...", "Saves the board and the track's FX chain under a name."),
            ("Save board only...", "Saves only the board; when loaded, it finds the FX already on the track by plug-in name."),
            ("Load board", "Loads a saved board on the track followed and the other selected tracks. A board saved with "
                           "its FX chain <b>replaces</b> the FX of those tracks (confirmation, Ctrl+Z works)."),
            ("Delete saved board / Open boards folder", "Manage the saved boards (Data/ReNo_BoardBuddy/boards)."),
            ("Copy / Paste board", "Copy the board, paste it on another track (and the selected tracks)."),
            ("Copy page / Clear page / Clear board", "Copy page A to B (or back), clear a page or the board."),
            ("Clear the meter row", "Empties the meter row."),
        ]),
        ("p", "A track's board is stored <b>in the track</b>: it follows the project, project templates and track "
              "templates. The global board is stored in REAPER's settings. A saved board can also be applied by <b>Strip Buddy</b> "
              "(Board column of its Setup tab)."),
        ("h1", "5. The meter row"),
        ("p", "A row of 8 cells (the Meters 1 and Meters 2 blocks) shows what your plug-ins measure: gain, spectrum, VU meter, tuner, gain "
              "reduction, level. It never takes the place of a knob, it is the same on pages A and B, and it is saved with the "
              "board. The <b>Blocks</b> button at the top shows or hides its two blocks."),
        ("draw", "meters"),
        ("table2", [
            ("RMdelta (OUT instance)", "The gain added or removed by the FX placed between IN and OUT: Needle, Bar or History."),
            ("RMprobe", "Spectrum, VU meter or Peak, with the view, top and RANGE set in the probe."),
            ("RMguitartuner 1.1 or later", "The note and its offset in cents. With an older version, the meter asks for the update."),
            ("Gain reduction", "For ReaComp and the plug-ins that report their gain reduction to REAPER. For the others, use RMdelta."),
            ("Level", "The peak level of the track (of the master for the global board)."),
        ]),
        ("table_g", [
            ("Double-click an empty cell", "Adds the next meter found on the track."),
            ("Right-click > Fill the row automatically", "Adds everything found, as long as there is room."),
            ("Right-click > Assign meter", "Pick the meter in the list."),
            ("Right-click > Style / Width", "Change the look, and the width. A meter can run over both blocks when they are "
                                            "side by side, or take both (4 x 2) when Meters 2 is right under Meters 1."),
            ("Right-click > Rename / Clear meter", "Change the label, or empty the cell."),
            ("Double-click a meter", "Opens the plug-in."),
        ]),
        ("p", "RMdelta, RMprobe and RMguitartuner are free plug-ins of the ReNo Mellow repository. The <b>Display</b> also shows "
              "these meters in small size (right-click &gt; Meters to hide them). The web page does not show them."),
        ("h1", "6. The global board"),
        ("p", "The global board shows when no track is touched, or when you click <b>GLOBAL</b> (it then stays until you "
              "click TRACK). Its knobs and switches can drive:"),
        ("ul", ["parameters and bypass of the <b>master FX</b>;",
                "parameters and bypass of the <b>monitoring FX chain</b> (marked « (monitoring) » in the menus);",
                "<b>REAPER actions</b>: one action per switch, and for a knob two actions, one when turning right, one "
                "when turning left (zoom, scroll, volume by steps...)."]),
        ("p", "The global board is shared by all projects. If another project's master holds the same plug-ins, Board "
              "Buddy finds them by name."),
        ("h1", "7. MIDI controller and keys"),
        ("p", "In the action list (Actions &gt; Show action list), map the actions <b>ReNo Mellow - Board Buddy - Knob "
              "01</b> to <b>16</b> to your controller's knobs and <b>Switch 01</b> to <b>08</b> to its buttons (Add &gt; "
              "move the control). They act on the board shown, and <b>only while the Board Buddy window or its Display "
              "is open</b>."),
        ("table2", [
            ("Absolute CC (7 or 14-bit)", "The knob takes the value. With <b>pickup</b> (on by default), it only moves "
                                          "the parameter once it has reached its value: no jump when you change tracks."),
            ("Relative encoder", "One step per notch. If the direction is wrong: « Reverse encoders » setting."),
            ("Note or CC button", "Press = 127, release = 0: a momentary switch follows the button."),
            ("Keyboard shortcut", "A knob moves one step up; a switch is pressed."),
            ("AB button", "Follows the « A/B button » setting: changes page, or toggles track / global board."),
            ("Toggle page AB / Toggle Track Global", "Both functions, each on its own action."),
        ]),
        ("h1", "8. The Display"),
        ("p", "The action <b>ReNo Mellow - Board Buddy - Display</b> opens a small floating window, to place anywhere: "
              "track name, page, track or global board, last control moved and, in Full view, 24 mini indicators. While "
              "the Display is open, the MIDI actions work, even with the window closed."),
        ("draw", "display"),
        ("table_g", [
            ("Click on A / B", "Changes page."),
            ("Click on TRK / GLB", "Track board or global board."),
            ("Click a mini knob or LED", "Selects it (underlined)."),
            ("Wheel", "Sets the selected knob, or presses the selected switch."),
            ("Double-click a LED", "Presses the switch."),
            ("Double-click elsewhere", "Opens the Board Buddy window."),
            ("Right-click", "Menu: Full / Compact view, vertical layout, Dock in REAPER docker, close."),
            ("Drag", "Move the Display. Running its action again closes it."),
        ]),
        ("p", "The Display reopens at its place when REAPER starts if it was open (option in the settings)."),
        ("h1", "9. Web control"),
        ("p", "The page <b>BoardBuddy.html</b> shows the board on a phone or tablet: track name, A / B, TRK / GLB, the 16 "
              "knobs and the 8 switches."),
        ("ol", ["In REAPER: Preferences &gt; Control/OSC/web &gt; Add &gt; <b>Web browser interface</b>. Note the port.",
                "On the phone, on the same Wi-Fi network, open "
                "<b>http://&lt;computer IP address&gt;:&lt;port&gt;/BoardBuddy.html</b>.",
                "Slide a finger on a knob (two fingers: fine); touch a switch (hold it for a momentary switch)."]),
        ("draw", "web"),
        ("p", "The green dot means Board Buddy answers. As with MIDI, the page only works while the window or the "
              "Display is open."),
        ("h1", "10. Settings"),
        ("table2", [
            ("A/B button", "What the AB button action does: Pages A / B or Track / Global."),
            ("Colour / Size", "Green or orange, size 75 to 200 % (window and Display)."),
            ("Pickup", "Soft takeover of absolute MIDI knobs."),
            ("Encoder / wheel step / Reverse encoders", "Step of encoders and wheel; encoder direction."),
            ("Display", "Full or Compact view, horizontal or vertical layout, reopen at startup, open / close."),
            ("Dock in REAPER docker", "Puts the window in a REAPER docker."),
            ("Arrange blocks...", "Opens the grid of blocks (see § 4)."),
            ("Meters in the Display", "Shows or hides the meters in the Display."),
        ]),
        ("h1", "11. Actions"),
        ("table2", [
            ("ReNo Mellow - Board Buddy", "Main window (run again = close)."),
            ("... - Display", "Opens or closes the Display."),
            ("... - Knob 01 to Knob 16", "Knobs of the board shown (absolute, 14-bit or relative MIDI CC, wheel, keys)."),
            ("... - Switch 01 to Switch 08", "Switches of the board shown (note or CC button, keys)."),
            ("... - AB button / Toggle page AB / Toggle Track Global", "Pages and track / global board."),
        ]),
        ("p", "Pick any shortcuts and controls you like: the ones in this manual are examples."),
        ("h1", "12. FAQ"),
        ("qa", [
            ("My controller does nothing.",
             "The Board Buddy window or its Display must be open. Also check that the Knob / Switch action is mapped to "
             "the control in the action list."),
            ("The MIDI knob does not move the parameter.",
             "That is the pickup: move past the parameter's current value (shown under the window), or turn pickup off."),
            ("A slot shows « FX not found ».", "The FX was removed or replaced. Assign the slot again or put the FX back."),
            ("The global board does not work in another project.",
             "Its master FX are found by name: that project's master must hold the same plug-ins."),
            ("The web page stays red.",
             "Check the IP address and port, that the phone is on the same network, and that Board Buddy or its "
             "Display is open."),
        ]),
    ],
}

# ------------------------------------------------------------------ drawings (simplified, not screenshots)
import math
from reportlab.graphics.shapes import Polygon, PolyLine

BG = colors.HexColor("#1B1D21")
CELL = colors.HexColor("#2B2E34")
EMPTY = colors.HexColor("#202226")
BORDER = colors.HexColor("#3A3D44")
TXT = colors.HexColor("#E6E6E6")
MUT = colors.HexColor("#9A9EA6")
DIMM = colors.HexColor("#5E626A")
KNOB = colors.HexColor("#3B3F46")
EDGE = colors.HexColor("#101215")
ACC = colors.HexColor("#3FCF9A")
METAL = colors.HexColor("#6A6E76")


def arc_pts(cx, cy, r, a0, a1, n=24):
    # angles in degrees, counter-clockwise (PDF y goes up)
    return [v for i in range(n + 1) for v in (cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
                                              cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))]


def knob(d, cx, cy, r, v, enabled=True):
    d.add(PolyLine(arc_pts(cx, cy, r + 3, 225, -45), strokeColor=colors.HexColor("#15171A"), strokeWidth=2.2))
    if enabled and v:
        d.add(PolyLine(arc_pts(cx, cy, r + 3, 225, 225 - 270 * v), strokeColor=ACC, strokeWidth=2.2))
    d.add(Circle(cx, cy, r, fillColor=EDGE, strokeColor=None))
    d.add(Circle(cx, cy, r - 1.2, fillColor=KNOB if enabled else EMPTY, strokeColor=None))
    if enabled:
        a = math.radians(225 - 270 * v)
        d.add(Line(cx + math.cos(a) * r * 0.3, cy + math.sin(a) * r * 0.3, cx + math.cos(a) * (r - 3),
                   cy + math.sin(a) * (r - 3), strokeColor=TXT, strokeWidth=1.5))
    else:
        d.add(String(cx, cy - 3, "+", fontName="DV", fontSize=8, fillColor=DIMM, textAnchor="middle"))


def footswitch(d, cx, cy, r, led_y, on, enabled=True):
    d.add(Circle(cx, led_y, 2.6, fillColor=ACC if (on and enabled) else colors.HexColor("#2A2C30"), strokeColor=EDGE,
                 strokeWidth=0.4))
    hexa = [v for i in range(6) for v in (cx + (r + 2) * math.cos(math.pi / 3 * i), cy + (r + 2) * math.sin(math.pi / 3 * i))]
    d.add(Polygon(hexa, fillColor=EDGE, strokeColor=None))
    d.add(Circle(cx, cy, r, fillColor=METAL if enabled else EMPTY, strokeColor=None))
    if not enabled:
        d.add(String(cx, cy - 3, "+", fontName="DV", fontSize=8, fillColor=DIMM, textAnchor="middle"))


KN = [("RM1176", "Input", "24", .55), ("RM1176", "Output", "-6 dB", .4), ("RM1176", "Attack", "3", .3),
      ("RM1176", "Release", "5", .7), ("RM1373", "Low", "+2 dB", .6), ("RM1373", "Mid", "-1.5 dB", .45),
      ("RM1373", "High", "+3 dB", .65), None]
SW = [("RM1176", "Ratio", "8:1", True), ("RM1176", "Bypass", "ON", True), ("RM1373", "HPF", "80 Hz", False), None]


def d_board():
    kh, gap, sh = 26, 3, 24
    W, H = 174 * mm, 38 + 2 * (kh + gap) + 6 + sh + 8
    d = Drawing(W, H)
    d.add(Rect(0, 0, W, H, rx=6, ry=6, fillColor=BG, strokeColor=None))
    d.add(Rect(8, H - 20, 3, 12, fillColor=colors.HexColor("#C95A5A"), strokeColor=None))
    d.add(String(16, H - 18, "Bass DI", fontName="DVB", fontSize=10, fillColor=TXT))
    x = W - 8
    for lab, on in (("...", False), ("Board", False), ("GLOBAL", False), ("TRACK", True), ("B", False), ("A", True)):
        w = max(14, len(lab) * 5.2 + 8)
        x -= w
        d.add(Rect(x, H - 21, w, 13, rx=2, ry=2, fillColor=ACC if on else CELL, strokeColor=None))
        d.add(String(x + w / 2, H - 17, lab, fontName="DVB", fontSize=6.5, fillColor=colors.HexColor("#111214") if on else TXT,
                     textAnchor="middle"))
        x -= 3
    d.add(String(8, H - 31, "Page A  -  right-click a slot to assign it, double-click an empty slot = last touched parameter",
                 fontName="DV", fontSize=5.5, fillColor=MUT))
    cw, gap = (W - 16 - 7 * 3 - 5) / 8, 3
    def cx(i): return 8 + i * (cw + gap) + (5 if i > 3 else 0)
    for row in range(2):
        for i in range(8):
            y = H - 38 - (row + 1) * (kh + gap)
            data = KN[i] if row == 0 else (None if i > 1 else (("RM1982Pre", "Drive", "4.5", .45) if i == 0 else ("RM1982Pre", "Color", "4000", .8)))
            d.add(Rect(cx(i), y, cw, kh, rx=3, ry=3, fillColor=CELL if data else EMPTY, strokeColor=BORDER, strokeWidth=0.4))
            d.add(String(cx(i) + 2, y + kh - 5, "K%02d" % (row * 8 + i + 1), fontName="DV", fontSize=3.6, fillColor=DIMM))
            if data:
                d.add(String(cx(i) + 11, y + kh - 5, data[0], fontName="DV", fontSize=3.6, fillColor=MUT))
            knob(d, cx(i) + cw / 2, y + kh * 0.55, 5.5, data[3] if data else 0, bool(data))
            d.add(String(cx(i) + cw / 2, y + 4.5, data[1] if data else "empty", fontName="DV", fontSize=4.2,
                         fillColor=TXT if data else DIMM, textAnchor="middle"))
            if data:
                d.add(String(cx(i) + cw / 2, y + 1, data[2], fontName="DV", fontSize=3.6, fillColor=ACC, textAnchor="middle"))
    y = 8
    for i in range(8):
        data = SW[i] if i < len(SW) else None
        d.add(Rect(cx(i), y, cw, sh, rx=3, ry=3, fillColor=CELL if data else EMPTY, strokeColor=BORDER, strokeWidth=0.4))
        d.add(String(cx(i) + 2, y + sh - 5, "S%02d" % (i + 1), fontName="DV", fontSize=3.6, fillColor=DIMM))
        footswitch(d, cx(i) + cw / 2, y + sh * 0.47, 4.2, y + sh - 8, data[3] if data else False, bool(data))
        d.add(String(cx(i) + cw / 2, y + 2, data[1] if data else "empty", fontName="DV", fontSize=4.2,
                     fillColor=TXT if data else DIMM, textAnchor="middle"))
    return d


def d_display():
    W, H = 120 * mm, 22 * mm
    d = Drawing(W, H)
    d.add(Rect(0, 0, W, H, rx=5, ry=5, fillColor=BG, strokeColor=BORDER, strokeWidth=0.5))
    d.add(Rect(6, H - 17, 2.5, 11, fillColor=colors.HexColor("#C95A5A"), strokeColor=None))
    d.add(String(12, H - 15, "Bass DI", fontName="DVB", fontSize=9, fillColor=TXT))
    d.add(Rect(70, H - 17, 12, 11, rx=2, ry=2, fillColor=ACC, strokeColor=None))
    d.add(String(76, H - 14, "A", fontName="DVB", fontSize=7, fillColor=colors.HexColor("#111214"), textAnchor="middle"))
    d.add(Rect(84, H - 17, 20, 11, rx=2, ry=2, fillColor=CELL, strokeColor=BORDER, strokeWidth=0.4))
    d.add(String(94, H - 14, "TRK", fontName="DVB", fontSize=6, fillColor=TXT, textAnchor="middle"))
    d.add(String(112, H - 10, "K03  RM1176", fontName="DV", fontSize=5, fillColor=MUT))
    d.add(String(112, H - 17, "Attack  3", fontName="DV", fontSize=6.5, fillColor=ACC))
    vals = [.55, .4, .3, .7, .6, .45, .65, 0, .45, .8, 0, 0, 0, 0, 0, 0]
    x = 6
    for n, v in enumerate(vals):
        if n and n % 4 == 0:
            x += 3
        d.add(Rect(x, 4, 4, 11, fillColor=colors.HexColor("#15171A") if (v or n < 10) else EMPTY, strokeColor=None))
        if v:
            d.add(Rect(x, 4, 4, 11 * v, fillColor=ACC, strokeColor=None))
        if n == 2:
            d.add(Rect(x - 0.6, 3.4, 5.2, 12.2, fillColor=None, strokeColor=TXT, strokeWidth=0.5))
        x += 6
    x += 6
    for i, on in enumerate((True, True, False, None, None, None, None, None)):
        if i == 4:
            x += 3
        d.add(Circle(x + 2, 9.5, 2.2, fillColor=ACC if on else (EMPTY if on is None else colors.HexColor("#2A2C30")),
                     strokeColor=EDGE, strokeWidth=0.4))
        x += 6
    return d


def d_web():
    W, H = 60 * mm, 26 + 2 * 29 + 4 + 24 + 14
    d = Drawing(W, H)
    d.add(Rect(0, 0, W, H, rx=9, ry=9, fillColor=colors.HexColor("#0E0F11"), strokeColor=None))
    d.add(Rect(4, 6, W - 8, H - 12, rx=5, ry=5, fillColor=BG, strokeColor=None))
    d.add(Rect(8, H - 19, 2, 8, fillColor=colors.HexColor("#C95A5A"), strokeColor=None))
    d.add(String(13, H - 17, "Bass DI", fontName="DVB", fontSize=7, fillColor=TXT))
    d.add(Circle(56, H - 14.5, 1.8, fillColor=ACC, strokeColor=None))
    x = 64
    for lab, on in (("A", True), ("B", False), ("TRK", True), ("GLB", False)):
        w = 13 if len(lab) == 1 else 17
        d.add(Rect(x, H - 20, w, 10, rx=2, ry=2, fillColor=ACC if on else CELL, strokeColor=None))
        d.add(String(x + w / 2, H - 17, lab, fontName="DVB", fontSize=5, fillColor=colors.HexColor("#111214") if on else TXT,
                     textAnchor="middle"))
        x += w + (2 if lab != "B" else 5)
    cw = (W - 8 - 3 * 3 - 4) / 4
    vals = [.55, .4, .3, .7, .6, .45, .65, 0]
    for i, v in enumerate(vals):
        col, row = i % 4, i // 4
        x0, y0 = 6 + col * (cw + 3), H - 26 - 26 - row * 29
        d.add(Rect(x0, y0, cw, 26, rx=3, ry=3, fillColor=CELL if v else EMPTY, strokeColor=BORDER, strokeWidth=0.4))
        knob(d, x0 + cw / 2, y0 + 14, 7, v, bool(v))
        d.add(String(x0 + cw / 2, y0 + 2.5, KN[i][1] if KN[i] else "empty", fontName="DV", fontSize=4.2,
                     fillColor=TXT if v else DIMM, textAnchor="middle"))
    for i in range(4):
        x0, y0 = 6 + i * (cw + 3), 10
        on = i < 2
        d.add(Rect(x0, y0, cw, 24, rx=3, ry=3, fillColor=CELL if i < 3 else EMPTY, strokeColor=BORDER, strokeWidth=0.4))
        footswitch(d, x0 + cw / 2, y0 + 10, 5, y0 + 19.5, on, i < 3)
    return d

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


def build(lang, out):
    t = T[lang]
    doc = Doc(os.path.join(out, t["file"]), lang)
    story = []
    story += [Spacer(1, 45 * mm), Paragraph(NAME, S["title"]), Spacer(1, 6 * mm), Paragraph(t["sub"], S["sub"]),
              Spacer(1, 4 * mm), Paragraph("%s — version %s" % (t["manual"], VERSION), S["sub"]),
              Spacer(1, 8 * mm), Image(os.path.join(HERE, "ReNo_BoardBuddy.png"), width=54 * mm, height=18 * mm),
              Spacer(1, 8 * mm), Paragraph(t["other"], S["center"]), Spacer(1, 3 * mm),
              Paragraph('<link href="%s" color="blue">%s</link>' % (URL_REPO, URL_REPO), S["center"]),
              Spacer(1, 16 * mm), Paragraph(t["toc"], S["h2"])]
    toc = TableOfContents()
    toc.levelStyles = [S["toc1"]]
    story += [toc, PageBreak()]

    body = t["body"]
    i = 0
    while i < len(body):
        item = body[i]
        if item[0] in ("h1", "h2"):
            head = Paragraph(item[1], S[item[0]])
            # a heading never ends a page: keep it with a drawing or the first paragraph after it
            if i + 1 < len(body) and body[i + 1][0] not in ("h1", "h2"):
                rr = render(body[i + 1], lang)
                first = rr[:1]
                if first and isinstance(first[0], KeepTogether):
                    first = list(first[0]._content)
                story.append(KeepTogether([head] + first))
                story += rr[1:]
                i += 2
                continue
            story.append(head)
        else:
            story += render(item, lang)
        i += 1
    doc.multiBuild(story)
    return os.path.join(out, t["file"])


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
        return [table(val, t["head2"]), Spacer(1, 4)]
    if kind == "table_g":
        return [table(val, t["head_g"]), Spacer(1, 4)]
    if kind == "qa":
        out = []
        for q, a in val:
            out.append(KeepTogether([Paragraph("<b>%s</b>" % q, S["p"]), Paragraph(a, S["p"])]))
        return out
    if kind == "draw" and val == "meters":
        w = 170 * mm
        return [KeepTogether([Image(os.path.join(HERE, "BoardBuddy_meters.png"), width=w, height=w * 335 / 1490),
                              Paragraph(t["cap_m"], S["cap"])])]
    if kind == "draw" and val in ("wide", "arrange"):
        png = os.path.join(HERE, "BoardBuddy_%s.png" % val)
        iw, ih = ImageReader(png).getSize()
        w = (170 if val == "wide" else 110) * mm
        return [KeepTogether([Image(png, width=w, height=w * ih / iw),
                              Paragraph(t["cap_w" if val == "wide" else "cap_a"], S["cap"])])]
    if kind == "draw":
        dw = {"board": d_board, "display": d_display, "web": d_web}[val]()
        return [KeepTogether([dw, Paragraph(t["cap"], S["cap"])])]
    return []


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
    for lg in ("fr", "en"):
        print(build(lg, out))
