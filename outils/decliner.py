#!/usr/bin/env python3
"""Décline la page du Pays Giennois pour la Communauté de communes des Loges."""
import re, sys
SRC = "/home/claude/geo/site/index.html"; DST = "/home/claude/loges/site/index.html"
s = open(SRC, encoding="utf-8").read()
manque = []
def R(a, b, n=1):
    global s
    c = s.count(a)
    if c == 0: manque.append(a[:90]); return
    if n and c != n: manque.append(f"[{c}x] " + a[:90])
    s = s.replace(a, b)
def RX(pat, b, flags=re.S):
    global s
    s2, k = re.subn(pat, lambda m: b, s, flags=flags)
    if not k: manque.append("RX " + pat[:90])
    s = s2

# ------------------------------------------------------------ charte
R("/* Charte inspirée du MEPAG : bleu marine, bleu, rouge, blanc. Titres Montserrat, texte Open Sans (polices hébergées avec le site). */",
  "/* Charte inspirée de la Communauté de communes des Loges : vert Loire, crème, rouille. Titres Raleway, texte Open Sans (polices hébergées avec le site). */")
RX(r"@font-face\{font-family:'Montserrat';[^}]*montserrat-latin-wght-normal[^}]*\}", "@font-face{font-family:'Raleway';font-style:normal;font-display:swap;font-weight:100 900;src:url(fonts/raleway-latin-wght-normal.woff2) format('woff2-variations');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}")
RX(r"@font-face\{font-family:'Montserrat';[^}]*montserrat-latin-ext-wght-normal[^}]*\}", "@font-face{font-family:'Raleway';font-style:normal;font-display:swap;font-weight:100 900;src:url(fonts/raleway-latin-ext-wght-normal.woff2) format('woff2-variations');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}")
s = s.replace("Montserrat", "Raleway")
R(":root{--faience:#16395e;--faience2:#006799;--azur:#e6eff7;--email:#f6f8fb;--brique:#e21d23;--brique2:#002c5e;--sable:#eaf0f6;--loire:#8fc3e6;--vert:#4f7a45;--encre:#16233a;--gris:#56637a;--ligne:#d7dee8;--carte:#fff;--auto:#2e7d4f;--mepag:#c86a14;--rose:#d9476f}",
  ":root{--faience:#0b5a40;--faience2:#108961;--azur:#e2f1ea;--email:#f9f6ee;--brique:#aa4422;--brique2:#084531;--sable:#efe8d8;--loire:#9ecbbf;--vert:#3f7a3a;--encre:#181818;--gris:#5b5a54;--ligne:#e1dacb;--carte:#fff;--auto:#2e7d4f;--mepag:#b5651d;--rose:#c85660}")
R("@media (prefers-color-scheme:dark){:root{--faience:#9cc1ef;--faience2:#7cc3ea;--azur:#18253a;--email:#0f1622;--brique:#ff6b6f;--brique2:#0b2342;--sable:#1d2838;--loire:#4b77a3;--vert:#9cc98f;--encre:#e8ecf1;--gris:#a6afbb;--ligne:#323a46;--carte:#1a212b;--auto:#7fd29f;--mepag:#f2a85a;--rose:#f08aa6}}",
  "@media (prefers-color-scheme:dark){:root{--faience:#8fd8bb;--faience2:#5cc89e;--azur:#132a21;--email:#0e1411;--brique:#e8906a;--brique2:#062a1e;--sable:#1c2620;--loire:#3f7c6b;--vert:#9cc98f;--encre:#ecebe5;--gris:#b3b0a7;--ligne:#2f3a33;--carte:#17201b;--auto:#7fd29f;--mepag:#f2a85a;--rose:#ec8f97}}")
# frise : vaguelettes de Loire au lieu des losanges
RX(r'\.losanges\{height:14px;background:url\("data:image/svg\+xml,[^"]*"\) repeat-x\}',
   """.losanges{height:16px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='40' height='16'%3E%3Crect width='40' height='16' fill='%23108961'/%3E%3Cpath d='M0 9 Q10 3 20 9 T40 9' stroke='%239ecbbf' stroke-width='2.4' fill='none'/%3E%3Cpath d='M0 14 Q10 8 20 14 T40 14' stroke='%23f9f6ee' stroke-width='1.6' fill='none' opacity='.7'/%3E%3C/svg%3E") repeat-x}""")
s = s.replace("rgba(14,37,64,", "rgba(8,48,34,")
R("url(img/gien.webp) center 35%/cover no-repeat", "url(img/hero.webp) center 45%/cover no-repeat")

# ------------------------------------------------------------ identité
R("<title>Vivre dans le Pays Giennois — prototype</title>", "<title>Vivre dans la Communauté de communes des Loges — prototype</title>")
R("dans un bassin d'emploi au bord de la Loire.", "dans une communauté de communes entre Loire et forêt d'Orléans.")
R("textes d'accueil et charte à valider par le MEPAG.", "textes d'accueil et charte à valider par la communauté de communes.")
R("À tenir à jour par le MEPAG", "À tenir à jour par la communauté de communes")
R('aria-label="Vivre dans le Pays Giennois, accueil"', 'aria-label="Vivre dans la Communauté de communes des Loges, accueil"')
RX(r'<svg width="42" height="42" viewBox="0 0 44 44" aria-hidden="true">.*?</svg>',
   '<svg width="42" height="42" viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="21" fill="#f9f6ee" stroke="#108961" stroke-width="2"/><path d="M13 23l5-9 4 6 3-4 6 7z" fill="#0b5a40"/><path d="M17 22v3M27 21v4" stroke="#0b5a40" stroke-width="1.6"/><path d="M8 28q3.5-3 7 0t7 0 7 0 7 0" stroke="#108961" stroke-width="2.4" fill="none" stroke-linecap="round"/><path d="M10 33q3-2.4 6 0t6 0 6 0 6 0" stroke="#9ecbbf" stroke-width="2" fill="none" stroke-linecap="round"/><circle cx="31" cy="13" r="2.6" fill="#aa4422"/></svg>')
R("<span><b>Vivre dans le Pays Giennois</b><small>Accueil des nouveaux salariés · prototype</small></span>",
  "<span><b>Vivre dans la Communauté de communes des Loges</b><small>Entre Loire et forêt · prototype</small></span>")

# ------------------------------------------------------------ accueil
R('<div class="credit">Gien, le château et la Loire · photo <a href="https://commons.wikimedia.org/wiki/File:Ch%C3%A2teau_et_%C3%A9glise_de_Gien_depuis_le_pont_(juillet_2025).JPG" target="_blank" rel="noopener">Florian Pépellin</a>, CC BY-SA 4.0</div>',
  '<div class="credit">Bateaux de Loire à Jargeau · photo <a href="https://commons.wikimedia.org/wiki/File:Pont_de_Jargeau_(1).JPG" target="_blank" rel="noopener">Roulex_45</a>, CC BY-SA 3.0</div>')
R("<p>Entre Sully-sur-Loire, Gien et Briare, la Loire sert de fil conducteur : écoles, cars Rémi, train pour Paris, châteaux pour le dimanche. Tapez une adresse : écoles, collège de secteur, santé, commerces et temps de trajet s'affichent, chacun avec sa source.</p>",
  "<p>Vingt communes entre la Loire et la forêt d'Orléans : des écoles à deux pas, des piscines intercommunales, le canal pour le dimanche… et la ville d'Orléans à vingt ou quarante minutes, quand on en a besoin. Tapez une adresse : écoles, collège de secteur, santé, commerces et temps de trajet s'affichent, chacun avec sa source.</p>")
R("placeholder=\"Ex. : 12 rue Jeanne d'Arc, Gien\"", "placeholder=\"Ex. : place du Martroi, Jargeau\"")
R('<div class="hint">Envie d\'essayer ? <button data-ex="quai Lenoir Gien">Quai Lenoir, Gien</button><button data-ex="Briare">Briare</button><button data-ex="Saint-Benoît-sur-Loire">Saint-Benoît-sur-Loire</button><button data-ex="Coullons">Coullons</button></div>',
  '<div class="hint">Envie d\'essayer ? <button data-ex="place du Martroi Jargeau">Place du Martroi, Jargeau</button><button data-ex="Châteauneuf-sur-Loire">Châteauneuf-sur-Loire</button><button data-ex="Fay-aux-Loges">Fay-aux-Loges</button><button data-ex="Combreux">Combreux</button></div>')
R('<div><b id="kPop">65 469</b><span>habitants dans <b style="display:inline;font:inherit;color:inherit" id="kCom">50</b> communes et 3 intercommunalités</span></div>',
  '<div><b id="kPop">43 544</b><span>habitants dans <b style="display:inline;font:inherit;color:inherit" id="kCom">20</b> communes</span></div>')
R('<div><b id="kEco">67</b><span>écoles, collèges et lycées</span></div>', '<div><b id="kEco">31</b><span>écoles et collèges</span></div>')
R('<div><b id="kArr">76</b><span>arrêts du réseau de cars Rémi</span></div>', '<div><b id="kArr">38</b><span>arrêts du réseau de cars Rémi</span></div>')
R('<div><b>6 trains</b><span>directs par jour de Gien à Paris-Bercy, ≈ 1 h 30</span></div>', '<div><b>≈ 35 min</b><span>en car de Châteauneuf au centre d\'Orléans, 13 départs par jour</span></div>')
BAND = [("chateau", "Le château de Châteauneuf-sur-Loire", "Castle_Chateauneuf_2007_02.jpg", "Manfred Heyde, CC BY-SA 4.0"),
        ("jargeau", "Bateaux de Loire à Jargeau", "Pont_de_Jargeau_(1).JPG", "Roulex_45, CC BY-SA 3.0"),
        ("canal", "Le canal d'Orléans à Fay-aux-Loges", "Canal_d%27Orl%C3%A9ans._L%E2%80%99Usine_Electrique_(now_Mus%C3%A9e_du_Canal_d%27Orl%C3%A9ans)._Fay_aux_Loges,_Loiret._-_panoramio.jpg", "Maarten Sepp, CC BY-SA 3.0"),
        ("foret", "La forêt d'Orléans, vue des Caillettes", "For%C3%AAt_d%27Orl%C3%A9ans_depuis_Les_Caillettes_01.JPG", "Wikineptune, CC BY-SA 3.0"),
        ("loire", "La Loire à Châteauneuf-sur-Loire", "Loire_river_in_Ch%C3%A2teauneuf-sur-Loire_A.jpg", "Wouter Hagens, CC BY-SA 4.0")]
band = '<section class="bandeau" aria-label="Les Loges en images"><div class="bphotos">' + "".join(
    f'<figure><img src="img/{f}.webp" alt="{t}" loading="lazy" width="800" height="530"><figcaption>{t}</figcaption></figure>' for f, t, _, _ in BAND) + \
    '</div><p class="bcredits">Photos Wikimedia Commons : ' + " · ".join(f'<a href="https://commons.wikimedia.org/wiki/File:{u}" target="_blank" rel="noopener">{t}</a>, {a}' for _, t, u, a in BAND) + ".</p></section>"
RX(r'<section class="bandeau" aria-label="Le Pays Giennois en images">.*?</section>', band)
R("<span>La visite en 7 escales et en vues à 360° : la Loire, Gien, le canal de Briare.</span>", "<span>La visite en 7 escales et en vues à 360° : la forêt, le canal d'Orléans, la Loire.</span>")
R("Cinq questions, et votre Pays Giennois sur mesure avec votre feuille de route.", "Cinq questions, et vos Loges sur mesure avec votre feuille de route.")
R("on vous prépare votre Pays Giennois sur mesure : trois communes faites pour vous", "on vous prépare vos Loges sur mesure : trois communes faites pour vous")
R('<button class="chip" data-v="gien" aria-pressed="true">Gien</button><button class="chip" data-v="briare" aria-pressed="false">Briare – Châtillon</button><button class="chip" data-v="sully" aria-pressed="false">Sully – Ouzouer</button><button class="chip" data-v="dampierre" aria-pressed="false">Centrale de Dampierre</button>',
  '<button class="chip" data-v="chateauneuf" aria-pressed="true">Châteauneuf-sur-Loire</button><button class="chip" data-v="jargeau" aria-pressed="false">Jargeau – Saint-Denis-de-l\'Hôtel</button><button class="chip" data-v="fay" aria-pressed="false">Fay-aux-Loges – Donnery</button><button class="chip" data-v="orleans" aria-pressed="false">Métropole d\'Orléans</button>')
R('<button class="chip" data-v="train" aria-pressed="false">Le train pour Paris</button>', '<button class="chip" data-v="train" aria-pressed="false">Rejoindre Orléans en car</button><button class="chip" data-v="foret" aria-pressed="false">La forêt et le canal</button>')

# ------------------------------------------------------------ visite
R("<h2>Le Pays Giennois en 7 escales</h2>", "<h2>Les Loges en 7 escales</h2>")
R("<p class=\"vis-intro\">Du canal de Briare à Saint-Benoît, laissez-vous porter par la Loire.", "<p class=\"vis-intro\">De la forêt d'Orléans à la Loire, en suivant le canal.")
R('aria-label="Carte du Pays Giennois et des escales de la visite"', 'aria-label="Carte des Loges et des escales de la visite"')
VIS = open("/home/claude/loges/visite_loges.js", encoding="utf-8").read().strip()
RX(r"const PANO_LIC=\"Licence Ouverte \(Etalab 2\.0\)\";\s*const VISITE=\[.*?\];", VIS)
R("`Vue 360° Panoramax · ${esc(v.auteur)} · ${PANO_LIC} · <a", "`Vue 360° Panoramax · ${esc(v.auteur)} · ${v.lic||PANO_LIC} · <a")
R('f=[`${fmtN(c.p)} habitants`,c.n==="Gien"?"ville centre":`≈ ${m} min de Gien en voiture`];', 'f=[`${fmtN(c.p)} habitants`,`≈ ${m} min d\'Orléans en voiture`];')
R("const t=km([c.lat,c.lon],POLE.gien)", "const t=km([c.lat,c.lon],POLE.orleans)")

# ------------------------------------------------------------ carte
R('<summary>', '<summary>', 0)
RX(r'<p>Contours colorés : <span style="color:#16395e">■</span> CC Giennoises · <span style="color:#4f7a45">■</span> CC Berry Loire Puisaye · <span style="color:#b9772c">■</span> CC du Val de Sully\.',
   '<p>Contours en vert : les 20 communes de la Communauté de communes des Loges.')
RX(r"Collège de secteur : carte scolaire officielle de l'Éducation nationale\. À Gien, le découpage se fait rue par rue ;[^<]*", "Collège de secteur : carte scolaire officielle de l'Éducation nationale ; dans les Loges, chaque commune dépend d'un seul collège. École de secteur : la mairie fixe le secteur ; le site affiche l'école la plus proche.")
R("Réalisation : prototype CD45 pour le MEPAG, décembre 2026.", "Réalisation : prototype CD45 pour la Communauté de communes des Loges, décembre 2026.")
R('aria-label="Carte interactive du Pays Giennois"', 'aria-label="Carte interactive des Loges"')

# ------------------------------------------------------------ travailler
R("<p class=\"lead\">Faïence, énergie, logistique, santé, BTP… Le Pays Giennois a un vrai tissu industriel, fédéré depuis 1966 par le Mouvement des entreprises du Pays Giennois. Et un réseau qui sait accueillir.</p>",
  "<p class=\"lead\">Industrie, agroalimentaire, logistique, artisanat, services à la personne… Une quinzaine de zones d'activités, de Saint-Denis-de-l'Hôtel à Fay-aux-Loges et Châteauneuf, et le bassin d'emploi d'Orléans à portée de route. Des entreprises qui recrutent, et un territoire qui sait accueillir.</p>")
R('data-lbl="MEPAG : liste des secteurs"><span>Industrie et production</span><span>Énergie</span><span>Arts de la table et savoir-faire</span><span>Logistique</span>',
  'data-lbl="CCL : liste des secteurs"><span>Industrie et production</span><span>Agroalimentaire</span><span>Logistique</span><span>Artisanat et BTP</span>')
R("<span>BTP</span><span>Services aux entreprises</span>", "<span>Services aux entreprises</span>")
R("Le nouveau salarié qui le souhaite rencontre un salarié déjà installé, d'une autre entreprise du réseau :", "Le nouveau salarié qui le souhaite rencontre un habitant déjà installé, volontaire :")
R("Les offres publiques du bassin remontent automatiquement. En plus, avec son accord, le MEPAG fait circuler le CV du conjoint auprès des entreprises adhérentes.",
  "Les offres publiques du territoire remontent automatiquement. En plus, avec son accord, la communauté de communes peut faire circuler le CV du conjoint auprès des entreprises locales partenaires.")
R("Un couple dont le conjoint a retrouvé un emploi grâce au réseau.", "Un couple dont le conjoint a retrouvé un emploi sur place.")
R("Un jeune diplômé venu d'Île-de-France : logement, train, vie sociale.", "Un jeune actif venu d'Orléans : pourquoi la campagne, ce qu'il y a gagné.")

# ------------------------------------------------------------ insolite
R("Office de tourisme du Val de Sully", "offices de tourisme du Loiret", 0)
RX(r'<p class="fid" style="margin[^>]*>Sources : [^<]*</p>', '<p class="fid" style="margin-top:18px">Sources : Inventaire général du patrimoine et Monuments historiques (château et canal) ; Comité des parcs et jardins de France ; musée de la Marine de Loire ; Département du Loiret (canal d\'Orléans, étang de la Vallée) ; Office national des forêts ; Chemins de mémoire (Maurice Genevoix) ; encyclopédies en ligne. Textes reformulés, à faire relire par les offices de tourisme et les communes.</p>')

# ------------------------------------------------------------ coulisses
R("Pour les élus et le MEPAG", "Pour les élus et la communauté de communes")
R("Un petit programme télécharge les sources, garde les 50 communes du bassin et régénère le site.", "Un petit programme télécharge les sources, garde les 20 communes de la communauté et régénère le site.")
R("<h4>3. Une courte liste tenue par le MEPAG</h4>", "<h4>3. Une courte liste tenue par la communauté de communes</h4>")
R("vert = automatique, orange = MEPAG.", "vert = automatique, orange = communauté de communes.")
R("<b>Le MEPAG a peu à tenir</b>", "<b>Peu de choses à tenir à la main</b>")
R("<h3>Ce que le MEPAG devra tenir à jour</h3>", "<h3>Ce que la communauté de communes devra tenir à jour</h3>")
R("Celle des écoles relève des mairies : à Gien, Briare, Sully-sur-Loire et Bray-Saint-Aignan, le site affiche l'école la plus proche et renvoie vers la mairie.",
  "Celle des écoles relève des mairies : le site affiche l'école la plus proche et renvoie vers la mairie.")
R("<b>Photographie au 10/12/2026.</b>", "<b>Photographie au 11/12/2026.</b>")
R("le MEPAG ne remplit qu'un tableau partagé.", "la communauté de communes ne remplit qu'un tableau partagé.")
R('<span class="badge b-auto">Le plus simple pour le MEPAG</span>', '<span class="badge b-auto">Le plus simple</span>')
R('<div class="prix">0 € pour le MEPAG</div>', '<div class="prix">0 € pour la communauté</div>')
R("<li>Le MEPAG remplit un tableau partagé, rien d'autre.</li><li>Réutilisable pour les autres bassins du Loiret.</li><li>Cadre : convention avec les 3 intercommunalités ; MEPAG partenaire du contenu.</li>",
  "<li>La communauté de communes remplit un tableau partagé, rien d'autre.</li><li>Même outil que pour le Pays Giennois : réutilisable pour toutes les intercommunalités du Loiret.</li><li>Cadre : convention, dans l'esprit de l'ingénierie Cap Loiret.</li>")
R('<h4 style="margin-top:8px">Netlify, compte du MEPAG</h4>', '<h4 style="margin-top:8px">GitHub ou Netlify, compte de la communauté</h4>')
R("<h4 style=\"margin-top:8px\">Le Département fournit, le MEPAG publie</h4>", "<h4 style=\"margin-top:8px\">Le Département fournit, la communauté publie</h4>")
R("<li>Le site du MEPAG (Netlify ou son hébergeur actuel) les affiche.</li><li>Utile si le MEPAG veut le site sous sa propre marque.</li>",
  "<li>Le site de la communauté de communes les affiche.</li><li>Utile pour intégrer l'outil au site cc-loges.fr.</li>")

# ------------------------------------------------------------ mentions et pied
R("Prototype de démonstration d'un portail d'accueil des nouveaux salariés du Pays Giennois, réalisé par les services du Département du Loiret pour être présenté au MEPAG (Mouvement des entreprises du Pays Giennois) et aux collectivités du bassin. Ce n'est pas un service officiel : il peut être modifié ou retiré à tout moment. Les textes d'accueil et la charte graphique doivent encore être validés par le MEPAG.",
  "Prototype de démonstration d'un portail d'accueil des nouveaux habitants et salariés de la Communauté de communes des Loges, réalisé par les services du Département du Loiret pour être présenté à la communauté de communes et à ses élus. Ce n'est pas un service officiel : il peut être modifié ou retiré à tout moment. Les textes d'accueil et la charte graphique, inspirée de celle de la communauté de communes sans en reprendre le logo, doivent encore être validés par elle.")
R('<b style="color:#fff;font-family:Raleway,sans-serif;font-size:1.05rem">Vivre dans le Pays Giennois</b> — prototype d\'un portail d\'accueil des nouveaux arrivants, proposé au MEPAG et aux collectivités du bassin.',
  '<b style="color:#fff;font-family:Raleway,sans-serif;font-size:1.05rem">Vivre dans la Communauté de communes des Loges</b> — prototype d\'un portail d\'accueil des nouveaux arrivants, proposé à la Communauté de communes des Loges.')
R("vues 360° Panoramax (Licence Ouverte) ; MEPAG. Extraction du 10/12/2026.", "vues 360° Panoramax (Licence Ouverte, CC BY-SA) ; photos Wikimedia Commons. Extraction du 11/12/2026.")
R('Liens : <a href="https://mepag.fr/">mepag.fr</a>', 'Liens : <a href="https://www.cc-loges.fr/">cc-loges.fr</a>')
R("SNCF, service-public.fr,", "SNCF, service-public.fr, Panoramax,", 0)

# ------------------------------------------------------------ JS : constantes territoire
JS = open("/home/claude/loges/donnees_loges.js", encoding="utf-8").read()
blocs = dict(re.findall(r"//==(\w+)\n(.*?)\n//==fin", JS, re.S))
RX(r"const EPCI=\{G:\{nom:\"CC Giennoises\".*?\}\};", blocs["EPCI"])
RX(r"// ---------- textes courts par commune \(MEPAG, à valider\) ----------\s*const TXT=\{.*?\};", blocs["TXT"])
RX(r"const POLE=\{gien:.*?\};", blocs["POLE"])
RX(r"const THEMES=\[.*?c:\"Mairie de la commune\"\}\];", blocs["THEMES"])
RX(r"const ILL=\{.*?\};\s*const INS=\[.*?\];", blocs["INS"])
RX(r"const AVENT=\[.*?\];\s*const QUIZ=\[.*?\];", blocs["AVENT"])
R('c.pole=["Gien","Briare","Sully-sur-Loire"].includes(c.n)', 'c.pole=["Châteauneuf-sur-Loire","Jargeau"].includes(c.n)')
RX(r'return \[\{t:"Gien, centre-ville",lat:47\.686,lon:2\.630\},.*?\]\.concat', 'return [{t:"Orléans, centre-ville",lat:47.9025,lon:1.905},{t:"Châteauneuf-sur-Loire, centre",lat:47.8643,lon:2.2165},{t:"Jargeau, centre",lat:47.8636,lon:2.1239},{t:"Fay-aux-Loges, centre",lat:47.9283,lon:2.1420}].concat')

# ------------------------------------------------------------ deuxième passe : code propre au territoire
R("Dans les 4 communes qui ont plusieurs écoles publiques (Gien, Briare, Sully-sur-Loire, Bray-Saint-Aignan), c'est la mairie qui fixe le secteur.", "Dans les communes qui ont plusieurs écoles publiques, c'est la mairie qui fixe le secteur.")
for a in ["MEPAG : réseau d'ambassadeurs", "Mixte : offres France Travail + réseau MEPAG", "MEPAG : dates des rencontres", "MEPAG : témoignages (accord écrit)", "MEPAG : un référent qui répond", "MEPAG / offices de tourisme : textes", "Mixte : données publiques + texte MEPAG", "MEPAG : référent", "MEPAG : contact local"]:
    R(a, a.replace("MEPAG", "CCL"), 0)
R("Même outil que pour le Pays Giennois : réutilisable", "Même outil que pour le Pays Giennois, réutilisable")
R("(voir la liste du MEPAG)", "(voir la liste de la communauté de communes)")
R("' · <b style=\"display:inline;color:var(--brique)\">adhérent MEPAG</b>'", "' · <b style=\"display:inline;color:var(--brique)\">entreprise partenaire</b>'")
R(" chez des adhérents du MEPAG`", " chez des entreprises partenaires`")
R("$('#kEco').textContent=D.ecoles.length", "$('#kEco').textContent=D.ecoles.filter(e=>!e[9]).length")
# gares : il n'y en a pas dans la communauté ; la plus proche est à Orléans
RX(r'const gareInfo=g=>\{const k=/Gien/\.test\(g\.t\).*?\};\n', 'const gareInfo=g=>{const T=D.trains&&D.trains["Orléans_aller"];if(!/Orl[ée]ans|Aubrais/.test(g.t)||!T||!T.length)return "";const f=T.filter(x=>x[2]<=75);return `${T.length} trains directs par jour en semaine entre Orléans et Paris-Austerlitz, dès ${fmtM(Math.min(...T.map(x=>x[2])))}`};\n')
R('Ici, c\'est plutôt ${c&&["Coullons","Cerdon","Isdes","Vannes-sur-Cosson","Viglain","Villemurlin","Saint-Florent-le-Jeune","Autry-le-Châtel","Cernoy-en-Berry"].includes(c.n)?"forêts et étangs de Sologne":c&&c.e==="B"?"bocage et canaux":"campagne et forêts"}.',
  'Ici, c\'est plutôt ${c&&FORET.includes(c.n)?"la forêt d\'Orléans et le canal":c&&["Tigy","Vienne-en-Val","Férolles","Sandillon"].includes(c.n)?"les portes de la Sologne":"la campagne du val de Loire"}.')
R('const t=k=>{const P={Gien:[47.686,2.630],Briare:[47.637,2.738],Sully:[47.765,2.373]}[k],d=km([c.lat,c.lon],P);', 'const t=k=>{const P={Orléans:[47.9025,1.905],Châteauneuf:[47.8643,2.2165],Jargeau:[47.8636,2.1239]}[k],d=km([c.lat,c.lon],P);')
R('En voiture : Gien ${t("Gien")} · Briare ${t("Briare")} · Sully ${t("Sully")}', 'En voiture : Orléans ${t("Orléans")} · Châteauneuf ${t("Châteauneuf")} · Jargeau ${t("Jargeau")}${D.trajets&&D.trajets[c.i]?` · en car Rémi vers Orléans : ${D.trajets[c.i].n} départ${D.trajets[c.i].n>1?"s":""} par jour, ≈ ${fmtM(D.trajets[c.i].med)}`:""}')
R('Envoyer le CV de votre conjoint(e) au référent emploi du MEPAG', "Envoyer le CV de votre conjoint(e) au service développement économique de la communauté")
R('M.includes("train")&&["Repérer les trains Gien – Paris-Bercy et étudier un abonnement","https://www.sncf-connect.com/"]', 'M.includes("train")&&["Repérer votre car Rémi vers Orléans et étudier un abonnement","https://www.remi-centrevaldeloire.fr/"]')
R('["Faire le point avec France Travail à Gien","https://www.francetravail.fr/"]', '["Faire le point avec France Travail","https://www.francetravail.fr/"]')
R('["Prendre un café avec votre ambassadeur du réseau",null]', '["Prendre un café avec votre ambassadeur",null]')
R('const LIEU={gien:"Gien",briare:"Briare – Châtillon",sully:"Sully – Ouzouer",dampierre:"la centrale de Dampierre"}[r.travail];', 'const LIEU={chateauneuf:"Châteauneuf-sur-Loire",jargeau:"Jargeau – Saint-Denis-de-l\'Hôtel",fay:"Fay-aux-Loges",orleans:"Orléans"}[r.travail];')
R('const PRI={train:"du train pour Paris",', 'const PRI={train:"d\'Orléans en car",foret:"de la forêt et du canal",')
R('. Voici ce que le Pays Giennois vous réserve.`', '. Voici ce que les Loges vous réservent.`')
R('" au fil de la Loire");', '" entre Loire et forêt");')
RX(r'const tuiles=\[\];const T=D\.trains\|\|\{\},gare=r\.travail==="briare"\?"Briare":"Gien",tr=T\[gare\+"_retour"\]\|\|\[\];\n if\(M\.includes\("train"\)&&tr\.length\)tuiles\.push\(\[.*?\]\);\n',
   'const tuiles=[];const tc=D.trajets&&D.trajets[Rr[0].c.i];\n if(M.includes("train")&&tc)tuiles.push([`≈ ${tc.med} min`,`en car de ${Rr[0].c.n} au centre d\'Orléans, ${tc.n} départ${tc.n>1?"s":""} par jour`]);\n else if(r.travail!=="orleans"){const d=km([Rr[0].c.lat,Rr[0].c.lon],POLE.orleans);tuiles.push([`≈ ${Math.round(d*1.3/(d*1.3<20?48:62)*60+2)} min`,`en voiture de ${Rr[0].c.n} au centre d\'Orléans`])}\n')
R('if(M.includes("loire"))tuiles.push', 'if(M.includes("foret"))tuiles.push(["35 000 ha","de forêt domaniale d\'Orléans, à deux pas"]);if(M.includes("loire"))tuiles.push')
RX(r'const photo=\(\(\)=>\{const e=EPCI\[Rr\[0\]\.c\.e\]\.nom;return .*?\}\)\(\);', 'const photo=(()=>{const n=Rr[0].c.n;return FORET.includes(n)?["canal","Le canal d\'Orléans à Fay-aux-Loges"]:/Jargeau|Saint-Denis|Darvoy|Sandillon|Férolles/.test(n)?["jargeau","Bateaux de Loire à Jargeau"]:["chateau","Le château de Châteauneuf-sur-Loire"]})();')
R('<p class="psur">Votre Pays Giennois</p>', '<p class="psur">Vos Loges</p>')
R("Un référent accueil du MEPAG peut vous rappeler pour préparer l'arrivée.", "Un référent accueil de la communauté de communes peut vous rappeler pour préparer l'arrivée.")
R("'● MEPAG / local'", "'● communauté de communes'")
# recommandations : « train » devient « rejoindre Orléans en car », nouvelle envie « forêt et canal »
R('if(M.includes("train")||M.includes("sansvoiture")){if(c.gare){sc+=18;why.push("gare")}else sc-=6}', 'const tc=D.trajets&&D.trajets[c.i];if(M.includes("train")){if(tc&&tc.n>=4){sc+=16;why.push("car direct pour Orléans")}else if(tc){sc+=6;why.push("car pour Orléans")}else sc-=6}\n  if(M.includes("foret")&&FORET.includes(c.n)){sc+=8;why.push("forêt et canal")}')
# catalogue des sources
D = __import__("json").load(open("/home/claude/loges/site/data.json", encoding="utf-8")); Aj = __import__("json").load(open("/home/claude/loges/site/adresses.json", encoding="utf-8"))
S = {c["i"] for c in D["communes"]}
def f(n): return f"{n:,}".replace(",", " ")
nadr = sum(len(x[4]) // 3 for x in Aj["s"]); osm = sum(len(D["L"][k]) for k in ["alim", "resto", "jeux", "irve", "heberg", "banque", "sport2", "terrains", "biblio", "patri"])
dpe = sum(c.get("dpe", [0])[0] for c in D["communes"])
src = f''' ["Adresses (recherche)","Base adresse nationale","En continu","ok","Branché : {f(nadr)} adresses"],
 ["Fond de carte","IGN : Plan IGN v2","En continu","ok","Branché : extrait figé jusqu'au zoom 12"],
 ["Communes et population","IGN BD TOPO (populations légales Insee)","Chaque année","ok","Branché : {len(D["communes"])} communes"],
 ["Écoles, collèges, lycées","Éducation nationale : annuaire de l'éducation","Chaque jour","ok","Branché : {len([e for e in D["ecoles"] if len(e)==9])} écoles et collèges, {len([e for e in D["ecoles"] if len(e)>9])} lycées de la métropole"],
 ["Cars Rémi (arrêts, lignes, trajets vers Orléans)","Région Centre-Val de Loire (GTFS)","À chaque changement de service","ok","Branché : {len(D["arrets"])} arrêts, {len(D["lignes"])} lignes"],
 ["Trains Orléans – Paris","SNCF (GTFS national)","À chaque changement de service","ok","Branché : {len(D["trains"].get("Orléans_aller",[]))} trains directs par jour"],
 ["Médecins, dentistes, kinés, infirmiers…","Assurance maladie : annuaire des professionnels de santé","En continu","ok","Branché : {len(D["L"]["ps"])} soignants libéraux"],
 ["Pharmacies, hôpitaux, maisons de santé, PMI, labos","Ministère de la Santé : FINESS","Chaque mois","ok","Branché : {len([x for x in D["L"]["finess"] if x[5] in S])} établissements, plus les hôpitaux et cliniques voisins"],
 ["Mairies, France services, CAF, CPAM, CCAS… (horaires, téléphone)","Annuaire de l'administration (service-public.fr)","En continu","ok","Branché : {len(D["L"]["sp"])} services"],
 ["Piscines, médiathèques, musées, zones d'activité","IGN : BD TOPO","Chaque trimestre","ok","Branché : {len(D["equip"])} équipements"],
 ["Commerces, restaurants, aires de jeux, sport, bornes de recharge, hébergements","OpenStreetMap (base collaborative)","En continu","ok","Branché : environ {round(osm,-1)} lieux"],
 ["Loyers","Carte des loyers de l'État","Chaque année","ok","Branché : loyers des maisons, {len(D["communes"])} communes"],
 ["Prix des ventes immobilières","DVF (Direction générale des finances publiques)","Deux fois par an","ok","Branché : ventes 2023-2025"],
 ["Fibre optique","Arcep","Chaque trimestre","ok","Branché : taux par commune"],
 ["Qualité de l'eau du robinet","Hub'eau (ministère de la Santé)","À chaque contrôle","ok","Branché : dernier contrôle par commune"],
 ["Risques naturels et technologiques","Géorisques","En continu","ok","Branché : risques par commune"],
 ["Résultats au brevet et au bac, effectifs des écoles","Éducation nationale : indicateurs de valeur ajoutée, effectifs par école","Chaque année","ok","Branché : {len(D["res"])} collèges et lycées, {len(D["eff"])} écoles"],
 ["Performance énergétique des logements (DPE)","ADEME : DPE des logements existants","En continu","ok","Branché : {f(dpe)} diagnostics, par commune"],
 ["Covoiturage","Base nationale des lieux de covoiturage (transport.data.gouv.fr)","En continu","ok","Branché : {len(D["L"].get("covoit",[]))} aires"],
 ["Défibrillateurs","OpenStreetMap et Géo'DAE","En continu","ok","Branché : {len(D["L"].get("dae",[]))} appareils"],
 ["Stationnements vélo, points d'eau potable","OpenStreetMap","En continu","ok","Branché : {len(D["L"].get("velo",[]))} et {len(D["L"].get("eau",[]))} points"],
 ["Associations","Répertoire national des associations (RNA)","Chaque mois","ok","Branché : {f(len(D["assos"]))} associations actives"],
 ["Sorties, événements, balades, sites, producteurs","DATAtourisme (offices de tourisme)","Chaque nuit","prevu","Script prêt : premier passage au branchement du robot"],
 ["Agences, entreprises qui recrutent, événements emploi","France Travail : Référentiel des agences, La Bonne Boite, Mes événements emploi","Chaque nuit","prevu","Script prêt : premier passage au branchement du robot"],
 ["Offres d'emploi détaillées","France Travail : API Offres d'emploi","En continu","prevu","Accès demandé (accès sous conditions) ; script prêt"],
 ["Collège public de secteur selon l'adresse","Éducation nationale : carte scolaire des collèges publics","À chaque révision","ok","Branché : {len(D["sect"]["uni"])} communes, un collège chacune"],
 ["École de secteur","Mairies : périmètres scolaires, non publiés en données ouvertes","À chaque révision","prevu","À demander aux mairies ; d'ici là, école la plus proche et renvoi vers la mairie"],
 ["Vues à 360° de la visite","Panoramax : Tourisme Loiret, SDIS 45 et contributeurs","Figé","ok","Branché : 6 vues choisies, copiées sur le site"],
 ["Places en crèche, médecins qui prennent de nouveaux patients, logements à louer","Aucune source ouverte","—","non","Renvoi vers un référent"]];'''
RX(r"const SOURCES=\[\n.*?\]\];", "const SOURCES=[\n" + src)
R('["Réseau d\'ambassadeurs","Chaque trimestre","Salariés volontaires, avec accord écrit (RGPD) et durée de conservation."]', '["Réseau d\'ambassadeurs","Chaque trimestre","Habitants volontaires, avec accord écrit (RGPD) et durée de conservation."]')
R('["Entreprises adhérentes et page recrutement","Chaque année","Nom, secteur, lien vers leurs offres."]', '["Entreprises partenaires et page recrutement","Chaque année","Nom, secteur, lien vers leurs offres."]')
R('["Offres réservées au réseau (facultatif)"', '["Offres réservées aux partenaires (facultatif)"')
# traductions : on remplace les entrées de la visite du Giennois
RX(r'"La visite en 7 escales et en vues à 360° : la Loire, Gien, le canal de Briare\.":"[^"]*",', '"La visite en 7 escales et en vues à 360° : la forêt, le canal d\'Orléans, la Loire.":"A 7-stop tour with 360° views: the forest, the Orléans canal, the Loire.",')
RX(r'"Cinq questions, et vos Loges sur mesure avec votre feuille de route\.":"[^"]*",', '"Cinq questions, et vos Loges sur mesure avec votre feuille de route.":"Five questions, and your tailor-made Loges with your moving checklist.",')
RX(r'"Le Pays Giennois en 7 escales":"[^"]*",', '"Les Loges en 7 escales":"The Loges in 7 stops",')
RX(r'"Du canal de Briare à Saint-Benoît, laissez-vous porter par la Loire\.[^"]*":"[^"]*",', '"De la forêt d\'Orléans à la Loire, en suivant le canal. Sur les vues à 360°, faites glisser l\'image pour regarder autour de vous. Comptez cinq minutes.":"From the Orléans forest to the Loire, following the canal. On the 360° views, drag the image to look around. It takes about five minutes.",')
RX(r'"Le canal à la campagne":"The canal in the countryside",.*?"À deux pas, l\'abbaye de Fleury garde les reliques de saint Benoît, patron de l\'Europe\.":"[^"]*"',
   '"La forêt au bout de la route":"The forest at the end of the road","Le canal d\'Orléans, à pied ou à vélo":"The Orléans canal, on foot or by bike","Reflets sur le canal":"Reflections on the canal","Un « petit Versailles » au bord de la Loire":"A “little Versailles” on the Loire","Le pont suspendu au petit matin":"The suspension bridge at dawn","Jargeau, de part et d\'autre du pont":"Jargeau, on both sides of the bridge","La Loire à vélo, cap sur Orléans":"The Loire by bike, heading for Orléans"')
R('"Le Pays Giennois des enfants":"The Pays Giennois for kids"', '"Les Loges des enfants":"The Loges for kids"')
R('"E.g. 12 rue Jeanne d\'Arc, Gien"', '"E.g. place du Martroi, Jargeau"')
R('title:"Vivre dans le Pays Giennois"', 'title:"Vivre dans la Communauté de communes des Loges"')
R('T("Le Pays Giennois des enfants")', 'T("Les Loges des enfants")')
s = s.replace("🏆 Explorateur du Pays Giennois !", "🏆 Explorateur des Loges !")
R('const tr=v.gare&&/Gien|Briare/.test(v.gare.t)&&D.trains?(D.trains[/Gien/.test(v.gare.t)?"Gien_aller":"Briare_aller"]||[]):[];', 'const tr=D.trains&&D.trains["Orléans_retour"]||[];const tc=c&&D.trajets&&D.trajets[c.i];')
R('${ligneK("🚆","Gare",v.gare,tr.length?"Trains directs vers Paris-Bercy en semaine : "+tr.map(x=>x[0].replace(":","h")).join(", "):"")}', '${tc?`<tr><td>🚌</td><td>Car Rémi vers Orléans</td><td>${tc.n} départ${tc.n>1?"s":""} par jour en semaine, premier à ${tc.premier.replace(":","h")}, ≈ ${tc.med} min</td><td></td></tr>`:""}${ligneK("🚆","Gare",v.gare,tr.length?"Depuis Orléans, trains directs vers Paris-Austerlitz : "+tr.length+" par jour en semaine":"")}')
s = s.replace("ienvenue au Pays Giennois !", "ienvenue dans les Loges !")
R('Vivre dans le Pays Giennois · prototype · données publiques au', 'Vivre dans la Communauté de communes des Loges · prototype · données publiques au')
R('🧒 Voir le Pays Giennois des enfants', '🧒 Voir les Loges des enfants')
# ------------------------------------------------------------ troisième passe : sources pas encore branchées, stockage local propre
R('function etat(d,ok,max){const a=ageJ(d);return {d,a,niv:a<=ok?"ok":a<=max?"retard":"panne"}}', 'function etat(d,ok,max){if(!d)return {d:null,a:null,niv:"attente"};const a=ageJ(d);return {d,a,niv:a<=ok?"ok":a<=max?"retard":"panne"}}')
R('pb=L.filter(x=>x[2].niv!=="ok")', 'pb=L.filter(x=>x[2].niv==="retard"||x[2].niv==="panne")')
R('const pill={ok:"✔ à jour",retard:"⏳ en retard",panne:"⚠ hors service"};', 'const pill={ok:"✔ à jour",retard:"⏳ en retard",panne:"⚠ hors service",attente:"◌ branchement à venir"};')
R('function noteFraich(st,quoi){if(st.niv==="ok")return "";', 'function noteFraich(st,quoi){if(st.niv==="ok")return "";if(st.niv==="attente")return `<p class="note-fraich attente">${quoi} : branchement prévu à la mise en service du robot de mise à jour.</p>`;')
R('const stA=etat(AG.maj,2,7);if(stA.niv==="panne")', 'const stA=etat(AG.maj,2,7);if(stA.niv==="attente")return "";if(stA.niv==="panne")')
R('.etat.panne{background:#fde8e8;color:#8a1116}', '.etat.panne{background:#fde8e8;color:#8a1116}.etat.attente{background:var(--sable);color:var(--gris)}.note-fraich.attente{background:var(--sable);color:var(--gris)}')
s = re.sub(r"(['\"`])pg-", r"\1ccl-", s)
s = s.replace("COM[e[4]].n", "(COM[e[4]]||{n:e[9]||\"\"}).n")
R('if(!EMP||!EMP.of){if(!D||!D.ft){el.innerHTML="";return}', 'if(!EMP||!EMP.of){if(!D||!D.ft||!D.ft.maj){el.innerHTML=D&&D.ft?OFFRES_ATT+\'<p class="note-fraich attente">Entreprises qui recrutent et événements emploi de France Travail : branchement prévu à la mise en service du robot de mise à jour.</p>\':"";return}')
# ------------------------------------------------------------ quatrième passe : couleurs codées en dur, chiffres, mobile
for a, b in [("#16395e", "#0b5a40"), ("#13213a", "#0a3326"), ("#173a66", "#0b5a40"), ("#c4161c", "#aa4422"), ("#e21d23", "#aa4422"), ("#002c5e", "#084531"), ("#18253a", "#132a21"), ("#16233a", "#181818")]:
    s = s.replace(a, b)
nadr2 = f(nadr)
s = s.replace("38 063", nadr2).replace("des 50 communes du bassin", "des 20 communes de la communauté").replace("50 communes du bassin", "20 communes de la communauté").replace("des 50 communes)", "des 20 communes)").replace("dans les 50 communes", "dans les 20 communes")
R('"mises à jour le "+dFr(mj);', '(mj?"mises à jour le "+dFr(mj):"données publiques au "+dFr(D.fige));')
s = s.replace("Un nouveau poste ici ? Trouvons", "Un nouveau poste ici\u00a0? Trouvons")
R("<p>Vingt communes entre la Loire et la forêt d'Orléans : des écoles à deux pas, des piscines intercommunales, le canal pour le dimanche… et la ville d'Orléans à vingt ou quarante minutes, quand on en a besoin. Tapez une adresse : écoles, collège de secteur, santé, commerces et temps de trajet s'affichent, chacun avec sa source.</p>",
  "<p>Vingt communes entre la Loire et la forêt d'Orléans, des écoles à deux pas, le canal pour le dimanche… et Orléans à vingt ou quarante minutes quand on en a besoin. Tapez une adresse : écoles, santé, commerces et trajets s'affichent, chacun avec sa source.</p>")
R("placeholder=\"Ex. : place du Martroi, Jargeau\"", "placeholder=\"Ex. : Grande Rue, Jargeau\"")
R('<button data-ex="place du Martroi Jargeau">Place du Martroi, Jargeau</button>', '<button data-ex="Grande Rue Jargeau">Grande Rue, Jargeau</button>')
R('"E.g. place du Martroi, Jargeau"', '"E.g. Grande Rue, Jargeau"')
s = s.replace("Sur la place du Martroi, une statue", "Sur la place du Martroy, une statue")
# ------------------------------------------------------------ cinquième passe : finitions mobile
R("Neuf petites histoires vraies, de la mosaïque carolingienne aux bateaux qui passent au-dessus de la Loire.", "Neuf petites histoires vraies, de l'allée des rhododendrons à l'andouille de Jargeau.")
s = s.replace('"Neuf petites histoires vraies, de la mosaïque carolingienne aux bateaux qui passent au-dessus de la Loire. ', '"Neuf petites histoires vraies, de l\'allée des rhododendrons à l\'andouille de Jargeau. ')
R("<span>Commerce et artisanat</span>", "<span>Commerce</span>", 0)
R("</style>\n<div class=\"proto\">", """@media (max-width:700px){.tbl-wrap{overflow:visible!important;border:0!important;background:none!important}.tbl-wrap thead{display:none}.tbl-wrap table,.tbl-wrap tbody,.tbl-wrap tr,.tbl-wrap td{display:block;width:100%}.tbl-wrap tr{border:1px solid var(--ligne);border-radius:12px;margin:0 0 10px;padding:10px 12px;background:var(--carte)}.tbl-wrap td{border:0!important;padding:2px 0!important;font-size:.86rem}.tbl-wrap td:first-child{font-size:.95rem}
nav.onglets{-webkit-mask-image:linear-gradient(90deg,#000 85%,transparent);mask-image:linear-gradient(90deg,#000 85%,transparent);scroll-snap-type:x proximity;padding-right:28px}nav.onglets a{scroll-snap-align:start;padding:8px 10px}
.hero h1{font-size:clamp(1.9rem,8.4vw,2.6rem)}.proto{font-size:.78rem}}
</style>
<div class="proto">""")
R("</script>\n</body>", """;(function(){const f=()=>{const a=document.querySelector('nav.onglets a[aria-current="page"]'),n=document.querySelector('nav.onglets');if(a&&n&&n.scrollWidth>n.clientWidth)n.scrollTo({left:a.offsetLeft-n.clientWidth/2+a.offsetWidth/2,behavior:'smooth'})};addEventListener('hashchange',()=>setTimeout(f,60));setTimeout(f,600)})();
</script>
</body>""")
# ------------------------------------------------------------ carte cadrée sur les Loges
R("maxBounds:[[47.28,1.85],[48.05,3.30]],zoomSnap:.5}).fitBounds([[47.483,2.14],[47.857,2.977]]);", "maxBounds:[[47.55,1.70],[48.20,2.70]],zoomSnap:.5}).fitBounds([[47.71,1.96],[48.05,2.45]]);")
R("maxNativeZoom:13,bounds:[[47.44,2.10],[47.90,3.02]],attribution:'Fond : Plan IGN (extrait du 10/12/2026)", "maxNativeZoom:12,bounds:[[47.65,1.89],[48.12,2.52]],attribution:'Fond : Plan IGN (extrait du 11/12/2026)")
R('"données publiques au "+dFr(D.fige)', '"photographie du "+dFr(D.fige)')
s = s.replace("zoom 13", "zoom 12")
R('const fdT=d=>d.slice(8,10)+"/"+d.slice(5,7);', 'const fdT=d=>d?d.slice(8,10)+"/"+d.slice(5,7):"—";')
R('function dehorsHTML(lat,lon,row){if(!TOUR)return "";', 'function dehorsHTML(lat,lon,row){if(!TOUR||!TOUR.maj)return "";')
R('function travailHTML(lat,lon,row){if(!D.ft)return "";', 'function travailHTML(lat,lon,row){if(!D.ft||!D.ft.maj)return "";')
# ------------------------------------------------------------ mobile : passer vite des résultats à la carte
R("</script>\n</body>", """;(function(){if(!matchMedia('(max-width:900px)').matches)return;const b=document.createElement('button');b.id='btnCarteMob';b.type='button';b.textContent='🗺 Voir la carte';document.body.appendChild(b);
 const vue=()=>{b.hidden=!location.hash.startsWith('#ma-carte')};addEventListener('hashchange',vue);vue();
 const m=()=>document.getElementById('map');let surCarte=false;
 const io=new IntersectionObserver(e=>{surCarte=e[0].isIntersecting;b.textContent=surCarte?'↑ Revenir aux résultats':'🗺 Voir la carte'},{threshold:.35});setTimeout(()=>{m()&&io.observe(m())},800);
 b.onclick=()=>{if(surCarte)document.querySelector('.panneau').scrollIntoView({behavior:'smooth'});else m().scrollIntoView({behavior:'smooth',block:'start'})};
 document.addEventListener('click',e=>{if(e.target.closest('.voir'))setTimeout(()=>m().scrollIntoView({behavior:'smooth',block:'start'}),50)})})();
</script>
</body>""")
R("</style>\n<div class=\"proto\">", """#map{scroll-margin-top:70px}#btnCarteMob{position:fixed;right:14px;bottom:calc(14px + env(safe-area-inset-bottom));z-index:1200;border:0;border-radius:999px;padding:12px 18px;background:var(--faience2);color:#fff;font:700 .92rem Raleway,sans-serif;box-shadow:0 8px 22px rgba(0,0,0,.28)}@media (prefers-color-scheme:dark){#btnCarteMob{color:#0d1726}}
</style>
<div class="proto">""")

R('<p style="margin:0 0 8px"><b>${fmtN(o.t12)}</b> offres d\'emploi diffusées en 12 mois dans le ${o.terr}, dont <b>${o.cdi12} %</b> en CDI (France Travail et sites partenaires, jusqu\'au ${o.p}).</p>', '${o?`<p style="margin:0 0 8px"><b>${fmtN(o.t12)}</b> offres d\'emploi diffusées en 12 mois dans le ${o.terr}, dont <b>${o.cdi12} %</b> en CDI (France Travail et sites partenaires, jusqu\'au ${o.p}).</p>`:""}')
R("L'emploi dans le bassin, en chiffres", "L'emploi sur le territoire")

open(DST, "w", encoding="utf-8").write(s)
print("non trouvés :", len(manque)); [print("  -", m) for m in manque]
