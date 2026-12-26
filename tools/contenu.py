"""Tous les textes du site SOS France Dépannage. Modifier ici, puis relancer : python3 tools/build.py

Apostrophes et espaces avant « : ; ? ! » sont mises en forme automatiquement par build.py.
"""

# ------------------------------------------------------------------ entreprise
MARQUE = "SOS France Dépannage"
# Identité de l'entreprise : à remplir quand elle sera connue. Vide = rien ne s'affiche, et les mentions légales restent « à compléter ».
SOCIETE = ""
TEL_AFFICHE = "06 75 89 83 05"
TEL_LIEN = "tel:+33675898305"
WA_AFFICHE = "06 75 89 83 05"
WA_NUMERO = "33675898305"
ADRESSE = ""
SIREN = ""
SIRET = ""

# Tarifs indicatifs TTC repris du site Plombi Express (main-d'œuvre, hors pièces). À VALIDER PAR L'ENTREPRISE.
PRIX = {
    "recherche-de-fuite": (149, "la recherche de fuite"),
    "debouchage-canalisation": (89, "le débouchage"),
    "chauffe-eau": (99, "le dépannage"),
    "installation-sanitaire": (149, "la pose d'un WC ou d'un lavabo"),
    "degat-des-eaux": (119, "la mise en sécurité"),
    "renovation-salle-de-bain": (None, "chaque salle de bain est chiffrée après une visite"),
    "assainissement": (249, "la vidange ou le curage"),
}
PRIX_NOTE = "Prix indicatifs TTC, main-d'œuvre, hors pièces. Le prix exact est annoncé après le diagnostic, avant les travaux."

# ------------------------------------------------------------------ premiers gestes (accueil + urgence)
GESTES = [
    {"id": "grosse-fuite", "icone": "droplets", "nom": "L'eau coule fort", "lien": "degat-des-eaux",
     "resume": "Un tuyau a cédé, l'eau jaillit ou se répand.",
     "gestes": ["Fermez le robinet d'arrêt général. Il est près du compteur : placard, garage, cave ou regard dehors.",
                "Coupez le disjoncteur général si l'eau approche d'une prise ou d'un appareil.",
                "Ouvrez un robinet en bas du logement pour vider ce qui reste dans les tuyaux."],
     "eviter": "Ne touchez aucun appareil électrique les pieds dans l'eau."},
    {"id": "plafond", "icone": "umbrella", "nom": "Le plafond goutte", "lien": "degat-des-eaux",
     "resume": "L'eau traverse un plafond, un mur ou un sol.",
     "gestes": ["Prévenez le voisin du dessus, puis le syndic si personne ne répond.",
                "Coupez l'électricité de la pièce au tableau, surtout s'il y a un plafonnier.",
                "Placez une bassine, écartez les meubles et photographiez les traces."],
     "eviter": "Ne percez pas un plafond qui gonfle : il peut tomber d'un coup."},
    {"id": "wc", "icone": "toilet", "nom": "Le WC est bouché", "lien": "debouchage-canalisation",
     "resume": "L'eau monte dans la cuvette ou ne descend plus.",
     "gestes": ["Ne tirez plus la chasse, même pour essayer.",
                "Fermez le petit robinet derrière la cuvette.",
                "Attendez que le niveau baisse, puis essayez une ventouse."],
     "eviter": "Pas de soude ni d'acide : ils attaquent les joints et brûlent la peau en cas d'éclaboussure."},
    {"id": "refoulement", "icone": "waves", "nom": "Les eaux usées remontent", "lien": "assainissement",
     "resume": "La douche, l'évier ou un regard refoulent en même temps.",
     "gestes": ["Arrêtez toute l'eau du logement, lave-linge et lave-vaisselle compris.",
                "Regardez si le regard extérieur est plein, sans y descendre.",
                "Demandez à vos voisins s'ils ont le même problème : la panne vient peut-être du réseau public."],
     "eviter": "Ne marchez pas pieds nus dans cette eau et tenez les enfants à l'écart."},
    {"id": "ballon-fuit", "icone": "heater", "nom": "Le chauffe-eau fuit", "lien": "chauffe-eau",
     "resume": "De l'eau sous le ballon ou un groupe de sécurité qui coule sans arrêt.",
     "gestes": ["Coupez le disjoncteur du chauffe-eau au tableau électrique.",
                "Fermez l'arrivée d'eau froide, sur le groupe de sécurité.",
                "Regardez d'où vient l'eau : le groupe, un raccord ou la cuve."],
     "eviter": "Ne remettez pas le courant tant que le ballon n'est pas plein d'eau."},
    {"id": "eau-froide", "icone": "thermometer", "nom": "Plus d'eau chaude", "lien": "chauffe-eau",
     "resume": "Le ballon ne chauffe plus ou fait sauter le courant.",
     "gestes": ["Vérifiez le disjoncteur du chauffe-eau et le contacteur heures creuses.",
                "Réenclenchez une seule fois.",
                "S'il saute de nouveau, laissez-le coupé et appelez."],
     "eviter": "N'ouvrez pas le capot du ballon sans avoir coupé le courant."},
    {"id": "compteur", "icone": "gauge", "nom": "Le compteur tourne seul", "lien": "recherche-de-fuite",
     "resume": "Tout est fermé et les chiffres avancent encore.",
     "gestes": ["Fermez le robinet de chaque WC et regardez de nouveau le compteur.",
                "S'il tourne toujours, fermez le robinet général entre deux utilisations.",
                "Notez l'index et l'heure : ces relevés aident à estimer le débit perdu."],
     "eviter": "N'attendez pas la prochaine facture : une fuite ne se rebouche pas seule."},
    {"id": "gel", "icone": "snowflake", "nom": "Un tuyau a gelé", "lien": "recherche-de-fuite",
     "resume": "Plus d'eau à un robinet, ou un tuyau fendu dans le garage.",
     "gestes": ["Fermez l'eau au robinet général avant le dégel.",
                "Ouvrez le robinet concerné pour laisser l'eau sortir.",
                "Réchauffez doucement la pièce, ou le tuyau avec un sèche-cheveux tenu au sec."],
     "eviter": "Jamais de flamme sur une canalisation."},
]

# ------------------------------------------------------------------ prestations
SERVICES = [
 {"slug": "recherche-de-fuite", "fait": ['Fuite visible sous un évier, un WC ou un chauffe-eau', 'Fuite cachée sous une dalle, dans un mur ou au jardin', 'Localisation par écoute, mise en pression ou caméra', 'Réparation, puis contrôle au compteur'], "bref": ("Comment trouver une fuite d'eau cachée ?", "Fermez tous les robinets et relevez le compteur : s'il avance en une heure, il y a une fuite. Un plombier la localise ensuite sans casser, par écoute acoustique, mise en pression ou caméra. Dans le Morbihan, notre recherche de fuite démarre à 149 € TTC et le prix de la réparation est annoncé avant les travaux."),
  "nom": "Recherche et réparation de fuite", "court": "Fuite d'eau", "photo": "fuite", "photo2": "fuite-2",
  "alt": "Un détecteur de fuite orange tenu au-dessus d'un sol extérieur", "alt2": "De l'eau jaillit d'un robinet de cuisine",
  "ligne": "Compteur qui tourne, tache au mur, facture en hausse : on trouve la fuite avant d'ouvrir.",
  "h1": "Recherche de fuite d'eau", "titre": "Recherche de fuite d'eau à Vannes, Lorient et dans le Morbihan",
  "lead": "La facture grimpe, une tache s'étend ou le compteur tourne la nuit. Nous localisons la fuite sans casser au hasard, puis nous la réparons.",
  "intro": ("Une petite fuite coûte plus cher qu'une grosse", [
      "Une canalisation qui éclate se voit : on coupe l'eau et on appelle. La fuite dangereuse pour votre budget est l'autre, celle qui suinte pendant des mois dans une dalle, derrière un carrelage ou entre le compteur et la maison. L'eau se perd, le mur se charge d'humidité et le voisin finit parfois par sonner.",
      "Elle se cache presque toujours aux mêmes endroits : sous une dalle, sur un vieux tuyau enterré dans le jardin, derrière un mur de granit ou dans une cloison de salle de bain refaite sans contrôle d'étanchéité. Plus tôt elle est localisée, plus la réparation reste petite."]),
  "signes": [("Le compteur avance", "Tous les robinets sont fermés et le petit index rouge bouge encore."),
             ("La facture monte", "Sans piscine remplie ni nouvelle personne dans la maison."),
             ("La peinture cloque", "Le papier peint se décolle, le bas du mur s'assombrit."),
             ("Ça sent le renfermé", "Une odeur de moisi persiste malgré l'aération."),
             ("La pression baisse", "Ou l'on entend couler alors que rien n'est ouvert.")],
  "methode": [("Isoler", "Nous coupons les circuits un par un : eau froide, eau chaude, chauffage, extérieur. Le compteur dit lequel perd."),
              ("Localiser", "Selon le cas : écoute acoustique, mise en pression, caméra dans les évacuations. Aucune de ces méthodes n'abîme le logement."),
              ("Chiffrer", "Le plombier vous montre le point de fuite et vous donne le prix de la réparation."),
              ("Réparer", "S'il faut ouvrir, l'ouverture se limite à l'endroit repéré et se fait avec votre accord."),
              ("Contrôler", "Le circuit est remis en pression, le compteur doit rester immobile.")],
  "focus": ("Faites baisser la facture d'eau", [
      "Si la fuite se trouve sur une canalisation d'eau potable après votre compteur, la loi peut plafonner votre facture. Il faut que la consommation ait dépassé le double de votre moyenne habituelle.",
      "Vous avez alors un mois après l'alerte de votre service d'eau pour lui envoyer une attestation de réparation. Notre facture précise l'endroit de la fuite et la date des travaux, ce que le service demande. Les fuites de chasse d'eau, de robinetterie ou de chauffage ne sont pas concernées."]),
  "conseils": ("Le test du compteur, en une heure", ["Fermez tous les robinets et les appareils qui utilisent l'eau.", "Photographiez le compteur, avec tous les chiffres.", "Attendez une heure sans tirer la chasse.", "Reprenez une photo. Si un chiffre a changé, l'eau part quelque part."]),
  "faq": [("Faut-il casser pour trouver la fuite ?", "Non, pas pour la chercher. Nous commençons par des méthodes qui n'abîment rien. Si la réparation demande d'ouvrir un mur ou un sol, nous vous montrons où et pourquoi avant de le faire."),
          ("Est-ce forcément une fuite si ma facture a doublé ?", "Pas toujours. Un WC qui coule en continu ou un groupe de sécurité usé suffisent. Fermez le robinet des WC et regardez si le compteur s'arrête : cela élimine la première cause."),
          ("L'assurance rembourse-t-elle la recherche de fuite ?", "Beaucoup de contrats habitation la prennent en charge lorsque la fuite a causé un dégât des eaux. Relisez votre contrat ou appelez votre assureur : notre facture détaillée sert de justificatif.")]},

 {"slug": "debouchage-canalisation", "fait": ['WC, évier, douche et baignoire', 'Canalisation et regard extérieur', 'Furet ou pompe, sans produit chimique', 'Écoulement vérifié avant de partir'], "bref": ('Combien coûte un débouchage dans le Morbihan ?', "Le débouchage d'un WC, d'un évier ou d'une douche démarre à 89 € TTC, main-d'œuvre comprise. Le prix final dépend de l'emplacement du bouchon et de l'outil nécessaire : pompe, furet manuel ou furet motorisé. Il vous est annoncé sur place, avant de commencer."),
  "nom": "Débouchage de WC et canalisations", "court": "Débouchage", "photo": "debouchage", "photo2": "evier",
  "alt": "Débouchage d'un WC avec une pompe à pression", "alt2": "Un plombier démonte le siphon sous un évier",
  "ligne": "Évier, douche, WC ou regard : au furet ou à la pompe, sans produit chimique.",
  "h1": "Débouchage de canalisation", "titre": "Débouchage de WC et canalisation à Vannes, Lorient et dans le Morbihan",
  "lead": "L'évier se vide mal, le WC remonte, une odeur revient par la douche. Nous retirons le bouchon à la main ou à la machine et vous disons pourquoi il s'est formé.",
  "intro": ("Un bouchon se retire, il ne se dissout pas", [
      "Graisse de cuisson, cheveux, savon, calcaire, lingettes : tout cela s'accumule pendant des mois avant le jour où l'eau ne passe plus. Les produits vendus en magasin percent parfois un petit passage dans le bouchon. L'eau s'écoule quelques jours, puis tout recommence, et entre-temps la soude a travaillé les joints.",
      "Un débouchage mécanique enlève la matière. C'est plus long qu'un flacon versé dans l'évier, mais le tuyau retrouve son diamètre."]),
  "signes": [("L'eau s'attarde", "L'évier ou la douche se vide de plus en plus lentement."),
             ("Ça gargouille", "Un siphon fait du bruit quand un autre appareil se vide."),
             ("Le WC remonte", "Le niveau monte dans la cuvette avant de redescendre."),
             ("L'odeur revient", "Un nettoyage du siphon ne suffit plus."),
             ("Le regard déborde", "L'eau sale sort dehors : la canalisation principale est prise.")],
  "methode": [("Situer le bouchon", "Un seul appareil touché : il est proche. Toute la maison : il est sur la conduite principale."),
              ("Choisir l'outil", "Démontage du siphon, pompe à pression, furet manuel ou motorisé selon la distance et la matière."),
              ("Vérifier l'écoulement", "Nous faisons couler l'eau longtemps, sur plusieurs appareils à la fois."),
              ("Chercher la cause", "Si le bouchon revient souvent, une caméra montre l'état du tuyau : pente inversée, racines, tuyau écrasé.")],
  "focus": ("Locataire ou propriétaire, qui paie ?", [
      "En location, l'entretien courant des évacuations revient en général au locataire : un bouchon de cheveux ou de lingettes est à sa charge. Si le tuyau est cassé, mal posé ou trop vieux, la réparation revient au propriétaire.",
      "Notre facture indique la cause du bouchon. Elle permet de trancher sans dispute."]),
  "conseils": ("Pour que ça ne recommence pas", ["Laissez figer la graisse dans la poêle et jetez-la à la poubelle.", "Aucune lingette dans les WC, même vendue comme biodégradable.", "Posez une grille sur la bonde de la douche et videz-la chaque semaine.", "Dévissez et rincez le siphon de l'évier deux fois par an."]),
  "faq": [("Utilisez-vous des produits chimiques ?", "Non. Pompe, furet et démontage du siphon retirent le bouchon sans attaquer les tuyaux."),
          ("J'ai déjà versé un déboucheur, que faire ?", "Dites-le nous au téléphone et n'ajoutez rien d'autre. Le plombier viendra avec les protections nécessaires. Ne mélangez jamais deux produits."),
          ("Débouchez-vous les regards extérieurs ?", "Oui, ainsi que la canalisation jusqu'à la limite de votre propriété. Au-delà, le réseau appartient en général à la commune ou à l'agglomération.")]},

 {"slug": "chauffe-eau", "fait": ['Panne, eau tiède ou disjoncteur qui saute', 'Fuite du ballon ou du groupe de sécurité', 'Réparation quand elle vaut le coup', 'Remplacement du ballon et remise en eau'], "bref": ('Chauffe-eau en panne : réparer ou remplacer ?', "Réparez si la cuve est saine et qu'une seule pièce est en cause : résistance, thermostat, anode ou groupe de sécurité. Remplacez si la cuve est percée ou si les pannes s'enchaînent. Le dépannage démarre à 99 € TTC, hors pièces, dans tout le Morbihan."),
  "nom": "Chauffe-eau et ballon", "court": "Chauffe-eau", "photo": "chauffe-eau", "photo2": "tuyaux",
  "alt": "Un chauffe-eau électrique blanc fixé au mur", "alt2": "Canalisations et vannes fixées sur un mur de briques",
  "ligne": "Panne, fuite, disjoncteur qui saute : réparer si ça vaut le coup, remplacer sinon.",
  "h1": "Dépannage de chauffe-eau", "titre": "Dépannage et remplacement de chauffe-eau à Vannes, Lorient et dans le Morbihan",
  "lead": "Plus d'eau chaude, un ballon qui fuit ou un disjoncteur qui saute. Nous cherchons la pièce en cause et vous disons franchement s'il faut réparer ou remplacer.",
  "intro": ("Dans le Morbihan, c'est la rouille qui use les ballons", [
      "Sur le granit et le schiste bretons, l'eau est douce et peu calcaire. Le tartre fait donc moins de dégâts qu'ailleurs. En revanche, une eau douce et légèrement acide attaque les métaux : l'anode du ballon s'use plus vite, puis c'est la cuve et les raccords qui rouillent.",
      "La plupart des pièces se changent pourtant sans remplacer l'appareil. Une résistance, un thermostat, une anode ou un groupe de sécurité coûtent bien moins qu'un appareil neuf."]),
  "signes": [("Eau froide partout", "Résistance, thermostat ou alimentation électrique."),
             ("Eau tiède", "Thermostat déréglé ou résistance fatiguée."),
             ("Le disjoncteur saute", "La résistance est sans doute en court-circuit."),
             ("Le groupe goutte toujours", "Pression trop forte ou groupe usé."),
             ("Eau rouillée", "L'anode est consommée, la cuve commence à souffrir.")],
  "methode": [("Mesurer", "Le plombier contrôle l'alimentation, la résistance, le thermostat et la pression d'arrivée."),
              ("Expliquer", "Vous voyez la pièce en cause et le prix de son remplacement, comparé à celui d'un ballon neuf."),
              ("Réparer ou remplacer", "La pièce est changée, ou le nouvel appareil posé avec son groupe de sécurité et ses raccords diélectriques."),
              ("Remettre en eau", "Le ballon est rempli, purgé puis remis sous tension. Aucun raccord ne doit perler.")],
  "focus": ("Réparer ou remplacer : comment décider", [
      "On répare quand la cuve est saine et qu'une seule pièce est en panne. On remplace quand la cuve est percée, car elle ne se ressoude pas, ou quand un appareil ancien enchaîne les pannes.",
      "Pour un appareil neuf, la taille se choisit selon le nombre de personnes et l'habitude des bains. Un modèle thermodynamique consomme moins d'électricité, mais il coûte plus cher et demande un local assez grand. Nous vous donnons les deux chiffres."]),
  "conseils": ("L'entretien qui le fait durer", ["Manœuvrez le groupe de sécurité une fois par mois, un quart de tour, quelques secondes.", "Réglez la température entre 55 et 60 °C : assez chaud contre les bactéries, sans gaspiller.", "Faites contrôler l'anode tous les deux à trois ans : en eau douce, c'est elle qui protège la cuve.", "Coupez le ballon si vous partez plus de quelques jours."]),
  "faq": [("Mon groupe de sécurité goutte, est-ce grave ?", "Quelques gouttes pendant la chauffe sont normales. S'il coule en permanence, il est usé ou la pression est trop forte. C'est une petite réparation, à ne pas laisser traîner."),
          ("Combien de temps pour changer un chauffe-eau ?", "En général une journée ou moins, une fois l'appareil choisi. Le délai réel dépend de l'accès et de la disponibilité du modèle : il figure sur le devis."),
          ("Intervenez-vous sur toutes les marques ?", "Oui, sur tous les ballons électriques. Pour un modèle ancien, nous vérifions d'abord que la pièce existe encore.")]},

 {"slug": "installation-sanitaire", "fait": ['WC, lavabo et évier', 'Douche et baignoire', 'Mitigeurs et robinets', 'Raccordement des machines'], "bref": ("Combien coûte la pose d'un WC ou d'un lavabo ?", "La pose démarre à 149 € TTC, hors matériel. Le prix dépend de l'état des arrivées et des évacuations, et du type d'appareil : un WC suspendu demande plus de travail qu'un WC posé. Vous pouvez fournir votre matériel."),
  "nom": "Robinetterie et sanitaires", "court": "Sanitaires", "photo": "sanitaire", "photo2": "robinet",
  "alt": "Un WC et un bidet suspendus blancs dans une salle de bain grise", "alt2": "Un robinet chromé au-dessus d'une baignoire",
  "ligne": "WC, lavabo, douche, mitigeur : pose, raccordement et contrôle d'étanchéité.",
  "h1": "Installation sanitaire", "titre": "Installation sanitaire à Vannes, Lorient et dans le Morbihan : WC, douche, robinetterie",
  "lead": "Un WC à remplacer, une douche à poser, un mitigeur qui a fait son temps. Nous posons, raccordons et testons, avec votre matériel ou le nôtre.",
  "intro": ("Bien raccordé, on n'y pense plus", [
      "Un équipement mal posé se rappelle toujours à vous : une goutte sous le meuble, une odeur, une évacuation lente, un tuyau qui cogne. Le travail visible prend une heure. Celui qui compte, ce sont les pentes, les joints et les supports qu'on ne verra plus.",
      "C'est pourquoi le plombier regarde d'abord vos arrivées d'eau, vos évacuations et la solidité du mur, avant de parler de modèle ou de couleur."]),
  "signes": [("WC", "Remplacement, WC suspendu sur bâti-support, mécanisme de chasse."),
             ("Douche et baignoire", "Receveur, paroi, colonne, baignoire remplacée par une douche."),
             ("Lavabo et évier", "Vasque, meuble, évier de cuisine, siphon."),
             ("Robinetterie", "Mitigeur, thermostatique, robinet d'arrêt grippé."),
             ("Machines", "Arrivée et évacuation de lave-linge ou lave-vaisselle.")],
  "signes_h": "Ce que nous posons",
  "methode": [("Regarder", "Arrivées, évacuations, pentes et murs : le plombier vérifie que le projet tient."),
              ("Détailler", "Le devis sépare les fournitures et la main-d'œuvre."),
              ("Poser", "Sols protégés, ancien équipement déposé, nouveau fixé et raccordé."),
              ("Tester", "Chaque raccord est contrôlé en eau, puis la pièce est nettoyée.")],
  "focus": ("Vous avez déjà acheté le matériel ?", [
      "Pas de problème, nous posons ce que vous fournissez. Envoyez-nous la référence avant de déballer : le plombier vérifie que l'entraxe, la sortie et le débit conviennent à votre installation.",
      "Si vous n'avez encore rien choisi, demandez conseil avant l'achat. Un mitigeur trop haut pour la vasque ou un WC à la mauvaise sortie coûte un aller-retour au magasin."]),
  "conseils": ("À vérifier avant d'acheter", ["La sortie de votre WC : au mur (horizontale) ou au sol (verticale).", "L'écart entre l'eau chaude et l'eau froide, souvent 15 cm pour une douche.", "L'état du robinet d'arrêt : s'il est bloqué, prévoyez de le changer.", "La marque NF, qui garantit la tenue des joints et des finitions."]),
  "faq": [("Peut-on remplacer un WC posé par un WC suspendu ?", "Le plus souvent, oui. Il faut un mur porteur ou un bâti-support fixé au sol, et une évacuation bien placée. Le plombier le vérifie pendant la visite."),
          ("Faites-vous aussi le carrelage ?", "Pour une simple pose, nous faisons la plomberie et l'équipement. Si la pièce est à refaire, voyez notre page rénovation de salle de bain."),
          ("Mon mitigeur goutte, faut-il le changer ?", "Pas forcément. Une cartouche neuve suffit souvent, si la marque la fournit encore.")]},

 {"slug": "degat-des-eaux", "fait": ["Arrêt de l'eau et mise en sécurité", "Recherche de l'origine", 'Réparation de la cause', 'Facture détaillée pour votre assurance'], "bref": ('Que faire en cas de dégât des eaux ?', "Coupez l'eau au robinet général, puis l'électricité si l'eau approche des prises. Prenez des photos, prévenez le voisin ou le syndic et appelez un plombier. Déclarez ensuite le sinistre à votre assureur dans les cinq jours ouvrés. La mise en sécurité démarre à 119 € TTC."),
  "nom": "Dégât des eaux", "court": "Dégât des eaux", "photo": "degat", "photo2": "fuite-3",
  "alt": "Le sol d'une cuisine recouvert d'eau", "alt2": "Une caméra thermique posée près d'une douche pour localiser une fuite",
  "ligne": "Arrêter l'eau, trouver la cause, réparer et documenter pour l'assurance.",
  "h1": "Dégât des eaux", "titre": "Dégât des eaux à Vannes, Lorient et dans le Morbihan : plombier et assurance",
  "lead": "Un tuyau éclate, le plafond goutte, la fuite vient de chez le voisin. Nous arrêtons l'eau, trouvons l'origine et vous remettons une facture utile à votre assureur.",
  "intro": ("D'abord arrêter l'eau, ensuite les papiers", [
      "Chaque minute compte : l'eau suit les dalles, descend les étages et s'infiltre sous les parquets. Coupez l'arrivée générale, puis appelez. Nous pouvons vous guider au téléphone pour trouver la vanne.",
      "Une fois l'eau arrêtée, tout se joue sur l'origine de la fuite. C'est elle qui détermine qui répare, qui déclare et quelle assurance intervient. Le plombier la constate et l'écrit noir sur blanc."]),
  "signes": [("Coupez l'eau", "Au robinet général, près du compteur."),
             ("Coupez le courant", "Si l'eau approche des prises, des lampes ou du tableau."),
             ("Prévenez", "Le voisin concerné, puis le syndic en copropriété."),
             ("Photographiez", "Les dégâts et la source, avant de nettoyer."),
             ("Mettez à l'abri", "Meubles, papiers et appareils, sur des cales ou dans une autre pièce.")],
  "signes_h": "Les cinq premières minutes",
  "methode": [("Sécuriser", "La fuite est arrêtée et le reste du logement remis en eau dès que c'est possible."),
              ("Trouver l'origine", "Canalisation, joint, appareil, évacuation ou infiltration : nous vérifions sans démolir."),
              ("Réparer la cause", "Avec un prix annoncé avant de commencer."),
              ("Écrire", "La facture décrit l'origine constatée et les travaux réalisés.")],
  "focus": ("Votre dossier d'assurance, étape par étape", [
      "Déclarez le sinistre à votre assureur dans les cinq jours ouvrés, par téléphone ou dans votre espace client. Si un voisin est touché, remplissez ensemble un constat amiable dégât des eaux : chacun en garde un exemplaire pour son assureur.",
      "Gardez les objets abîmés jusqu'à l'accord de l'assurance. Joignez les photos, la liste des biens touchés et notre facture. La prise en charge dépend ensuite de votre contrat."]),
  "conseils": ("Les pièces à garder", ["Les photos datées des dégâts et de la fuite.", "Le constat amiable signé, s'il y a un voisin.", "La facture du plombier, avec l'origine de la fuite.", "Les factures des biens abîmés, si vous les avez encore."]),
  "faq": [("Qui paie la réparation ?", "Cela dépend de l'origine : votre installation, celle d'un voisin ou les parties communes. Déclarez dans tous les cas à votre assureur. Notre facture l'aide à établir les responsabilités."),
          ("La fuite vient du voisin, pouvez-vous intervenir ?", "Oui, chez lui et avec son accord. S'il est absent, prévenez le syndic ou le propriétaire, qui peut faire couper la colonne."),
          ("Et le week-end ?", "Nous répondons 7 jours sur 7. Au téléphone, nous vous disons quoi couper et quel délai nous pouvons vraiment tenir pour votre commune.")]},

 {"slug": "renovation-salle-de-bain", "fait": ['Baignoire remplacée par une douche', "Salle d'eau supplémentaire", 'Pentes, raccords et étanchéité repris', 'Un seul interlocuteur, du devis à la réception'], "bref": ('Comment se passe une rénovation de salle de bain ?', 'Un plombier vient mesurer la pièce et vérifier les arrivées, les évacuations et les supports. Vous recevez un devis gratuit, poste par poste, avec un délai. Comptez quelques jours pour remplacer une baignoire par une douche, davantage pour une pièce entière.'),
  "nom": "Rénovation de salle de bain", "court": "Salle de bain", "photo": "salle-de-bain", "photo2": "sdb-bois",
  "alt": "Une salle de bain claire avec double vasque, baignoire et miroirs éclairés", "alt2": "Une salle de bain avec baignoire encastrée et lambris de bois",
  "ligne": "Douche à la place de la baignoire, WC suspendu, pièce refaite : un seul interlocuteur.",
  "h1": "Rénovation de salle de bain", "titre": "Rénovation de salle de bain à Vannes, Lorient et dans le Morbihan",
  "lead": "Remplacer la baignoire par une douche, créer une salle d'eau ou tout reprendre. Nous nous occupons de la plomberie, de l'étanchéité et de la pose, avec un devis poste par poste.",
  "intro": ("Ce qui ne se voit pas tient tout le reste", [
      "Un beau carrelage posé sur une mauvaise étanchéité se paie deux ans plus tard, souvent par une tache chez le voisin du dessous. Avant les finitions, nous reprenons les pentes d'évacuation, les raccords et l'étanchéité sous carrelage.",
      "Dans les longères, les maisons de bourg et les immeubles de la reconstruction, il y a presque toujours une surprise derrière la cloison : plomb, tuyau noyé, mur qui n'est pas droit. Nous la cherchons pendant la visite, pour qu'elle figure dans le devis et pas dans un avenant."]),
  "signes": [("Baignoire en douche", "À l'italienne ou avec un receveur extra-plat."),
             ("Salle d'eau en plus", "Dans une chambre, un garage ou sous un escalier."),
             ("Pièce modernisée", "Meuble-vasque, robinetterie, WC suspendu."),
             ("Accès facilité", "Douche de plain-pied, barres d'appui, siège.")],
  "signes_h": "Les projets que l'on nous confie",
  "methode": [("Visite", "Mesures, arrivées, évacuations, état du sol et des murs. Vous nous dites comment vous utilisez la pièce."),
              ("Devis", "Dépose, plomberie, équipements, étanchéité, finitions : chaque poste a son prix, avec un délai."),
              ("Chantier", "Dépose, réseaux, étanchéité, pose. Un point avec vous à chaque étape."),
              ("Réception", "Nous essayons chaque équipement ensemble, puis vous recevez la facture.")],
  "focus": ("Douche à l'italienne : possible chez vous ?", [
      "Il faut assez d'épaisseur sous le sol pour donner une pente à l'évacuation. Sur une dalle de plain-pied, c'est souvent faisable en la creusant. À l'étage, avec un plancher bois, un receveur extra-plat est la solution raisonnable : quelques centimètres de seuil et une étanchéité sûre.",
      "La plupart des travaux de rénovation dans un logement achevé depuis plus de deux ans bénéficient d'une TVA à 10 %. Le devis l'indique ligne par ligne."]),
  "conseils": ("À préparer avant la visite", ["Deux ou trois photos de la pièce actuelle et d'exemples que vous aimez.", "Les dimensions, même approximatives, et la position des évacuations.", "Une idée de budget : elle évite de chiffrer un projet qui n'est pas le vôtre.", "En copropriété, le règlement et les horaires de chantier autorisés."]),
  "faq": [("Combien de temps durent les travaux ?", "Quelques jours pour remplacer une baignoire par une douche, davantage pour une pièce entière. Le délai est écrit dans le devis, avant de commencer."),
          ("Pourrai-je utiliser les WC pendant le chantier ?", "Le plus souvent oui, le soir. Nous vous disons à l'avance les jours où l'eau sera coupée."),
          ("Le devis est-il gratuit ?", "Oui, visite comprise, et il ne vous engage à rien.")]},

 {"slug": "assainissement", "fait": ['Vidange de fosse et curage', 'Regard et poste de relevage', "Raccordement à l'égout", 'Mise en conformité après un contrôle du SPANC'], "bref": ("Qui s'occupe d'une fosse ou d'un regard bouché ?", "Entre la maison et la limite de propriété, l'installation est à la charge du propriétaire : un plombier la débouche, la répare ou la remet en conformité. Au-delà, c'est le service d'assainissement public. Nos interventions démarrent à 249 € TTC dans le Morbihan."),
  "nom": "Assainissement", "court": "Assainissement", "photo": "assainissement", "photo2": "assainissement-2",
  "alt": "Un technicien contrôle une cuve d'assainissement dans un jardin", "alt2": "Un technicien passe un furet motorisé dans un regard",
  "ligne": "Fosse, regard, poste de relevage, raccordement à l'égout, mise en conformité SPANC.",
  "h1": "Assainissement", "titre": "Assainissement à Vannes, Lorient et dans le Morbihan : fosse, regard, raccordement",
  "lead": "Une fosse qui déborde, un regard bouché, un raccordement à l'égout ou un rapport du SPANC à traiter. Nous diagnostiquons, chiffrons et réparons la partie privée.",
  "intro": ("Égout ou fosse : votre maison dépend de l'un des deux", [
      "À Vannes, à Lorient et dans la plupart des bourgs, les eaux usées partent au réseau public. Dans les hameaux, les fermes et une partie des maisons de bord de mer, elles sont souvent traitées sur place, avec une fosse toutes eaux, une ancienne fosse septique ou une micro-station.",
      "Dans les deux cas, ce qui se trouve entre le logement et la limite de propriété est à la charge du propriétaire. C'est là que nous intervenons."]),
  "signes": [("Tout s'écoule mal", "WC, douche et évier en même temps."),
             ("Les siphons gargouillent", "L'air ne circule plus dans les évacuations."),
             ("Ça remonte", "Par la douche, un siphon de sol ou un regard."),
             ("Le regard déborde", "Surtout après plusieurs jours de pluie."),
             ("L'herbe est trop verte", "Au-dessus de l'épandage, le sol reste mouillé.")],
  "methode": [("Diagnostiquer", "Côté privé ou côté public ? Une caméra passe dans la conduite si nécessaire."),
              ("Chiffrer", "Le prix est annoncé avant de commencer, avec un devis écrit pour les travaux."),
              ("Intervenir", "Furet, hydrocurage, pompe de relevage, clapet anti-retour ou reprise du tuyau, en protégeant le jardin."),
              ("Contrôler", "Nous faisons couler l'eau et vérifions chaque regard.")],
  "focus": ("Le SPANC, la vente et le raccordement", [
      "Le SPANC est le service public qui contrôle les installations individuelles. Pour vendre une maison non raccordée, il faut joindre au dossier un diagnostic de moins de trois ans. Si des travaux de conformité sont demandés, ils doivent être faits dans l'année qui suit la vente.",
      "Quand l'égout arrive dans votre rue, le raccordement est en principe obligatoire sous deux ans. Montrez-nous le rapport ou le courrier : nous distinguons ce qui est urgent de ce qui peut attendre, et nous le chiffrons."]),
  "conseils": ("Garder une fosse en bonne santé", ["Faites vidanger quand les boues atteignent la moitié de la cuve, environ tous les quatre ans.", "Gardez le bordereau du vidangeur agréé : le SPANC le demande.", "Nettoyez le préfiltre une à deux fois par an.", "Ne plantez pas d'arbre et ne roulez pas sur l'épandage."]),
  "faq": [("Faites-vous la vidange vous-mêmes ?", "La vidange d'une fosse est réservée à un vidangeur agréé. Nous l'organisons pour vous et réparons ce qui doit l'être autour : regards, préfiltre, tuyaux, pompe."),
          ("Qui paie si le bouchon est sous la rue ?", "Le service d'assainissement de votre commune ou de votre agglomération. Si notre diagnostic montre que le problème est public, nous vous disons qui appeler."),
          ("Les odeurs viennent-elles toujours de la fosse ?", "Non. Un siphon sec, une ventilation bouchée ou un joint de WC usé donnent la même odeur. On cherche là d'abord, c'est moins cher.")]},
]

# ------------------------------------------------------------------ secteurs
SECTEURS = [
 {"id": "vannes", "nom": "Vannes et la presqu'île de Rhuys", "court": "Vannes", "slug": "vannes-presqu-ile-de-rhuys",
  "texte": ["À Vannes, le centre ancien tient derrière ses remparts. Maisons à pans de bois, cloisons qui ne sont pas droites, évacuations qui font des détours : on y cherche une fuite avant d'ouvrir quoi que ce soit. Autour, à Saint-Avé, Séné ou Theix-Noyalo, les pavillons et les lotissements ont leur propre réseau enterré entre le compteur et la maison.",
            "Sur la presqu'île de Rhuys, de Sarzeau à Arzon, beaucoup de maisons restent fermées une partie de l'année. La remise en eau du printemps révèle les joints secs et les groupes de sécurité grippés. À l'Île-aux-Moines et à l'Île-d'Arz, tout se prépare avant le bateau."],
  "pannes": ["Fuites cachées dans des murs épais ou à pans de bois", "Fuites entre le compteur et la maison", "Remise en eau des résidences secondaires"]},
 {"id": "auray", "nom": "Auray, Quiberon et Belle-Île", "court": "Auray", "slug": "auray-quiberon-belle-ile",
  "texte": ["À Auray, les maisons du port de Saint-Goustan bordent la rivière, et leurs rez-de-chaussée ont intérêt à avoir des évacuations protégées. De Carnac à Quiberon, le vent et le sel usent les robinets extérieurs, les colliers et les raccords. Un chauffe-eau trop petit se remarque dès l'arrivée de la famille en été.",
            "À Belle-Île, à Houat et à Hœdic, la panne se diagnostique d'abord au téléphone, avec des photos et des dimensions, pour embarquer avec les bonnes pièces. Vers Pluvigner et Landaul, les longères et les fermes ont souvent leur assainissement individuel."],
  "pannes": ["Robinets et raccords rongés par l'air salin", "Chauffe-eau sous-dimensionnés pour l'été", "Fuites passées inaperçues dans une maison fermée"]},
 {"id": "lorient", "nom": "Lorient, Hennebont et le pays de Plouay", "court": "Lorient", "slug": "lorient-hennebont-plouay",
  "texte": ["Le centre de Lorient a été reconstruit après la guerre. Ses immeubles se ressemblent, leurs colonnes d'eau et leurs évacuations ont souvent le même âge, et quand une vanne d'étage est bloquée, c'est parfois tout le palier qui attend. À Lanester, Ploemeur ou Larmor-Plage, on trouve davantage de pavillons, avec des canalisations enterrées dans le jardin.",
            "À Hennebont, le Blavet traverse la ville et les logements proches des quais le savent : un clapet anti-retour en bon état évite que l'eau du réseau remonte par la douche. À Groix, la date dépend du bateau. Vers Plouay et Inguiniel, l'habitat est dispersé et les fosses sont fréquentes."],
  "pannes": ["Colonnes et vannes d'immeubles de la reconstruction", "Canalisations enterrées qui fuient au jardin", "Clapets anti-retour à poser ou à remplacer"]},
 {"id": "pontivy", "nom": "Pontivy, Baud et le pays de Gourin", "court": "Pontivy", "slug": "pontivy-baud-gourin",
  "texte": ["À Pontivy, les rues étroites du vieux centre côtoient les alignements de la ville napoléonienne. Dans les immeubles anciens, les salles d'eau ont souvent été ajoutées après coup, avec des évacuations à faible pente. Près du Blavet, les appareils des rez-de-chaussée méritent d'être protégés contre les refoulements.",
            "Vers Gourin, Le Faouët et Guémené-sur-Scorff, on est loin de la douceur de la côte : il gèle quelques nuits par an, assez pour fendre un tuyau dans un garage ou une dépendance. Les maisons en pierre et les corps de ferme mélangent souvent du cuivre, du PVC et parfois encore du plomb."],
  "pannes": ["Tuyaux gelés dans les garages et les dépendances", "Évacuations à faible pente qui se bouchent", "Raccords entre plomb, cuivre et PER"]},
 {"id": "ploermel", "nom": "Ploërmel, Josselin et Malestroit", "court": "Ploërmel", "slug": "ploermel-josselin-malestroit",
  "texte": ["Josselin et Malestroit se sont construites au bord de l'Oust. Dans les rues basses, quelques gestes comptent avant l'hiver : vérifier le clapet anti-retour, dégager les regards, poser les appareils un peu en hauteur. Les maisons anciennes y ont des murs épais, où une fuite peut suinter longtemps avant de se voir.",
            "Autour de Ploërmel, de Guer et de Mauron, les bourgs sont entourés de hameaux et de fermes. Une bonne partie des maisons ont une fosse et un épandage, à entretenir et à remettre en conformité lors d'une vente."],
  "pannes": ["Refoulements après de fortes pluies", "Fuites cachées dans des murs en pierre", "Fosses et épandages à remettre en état"]},
 {"id": "questembert", "nom": "Questembert, La Gacilly et la Vilaine", "court": "Questembert", "slug": "questembert-la-gacilly-vilaine",
  "texte": ["De Questembert à Rochefort-en-Terre et à La Gacilly, les maisons en pierre ont été agrandies par morceaux. Les réseaux y datent de plusieurs époques, et une petite salle de bain trouve parfois sa place sous l'escalier ou dans l'ancienne étable : il faut des installations compactes et des pentes bien calculées.",
            "Vers Muzillac, Damgan et Pénestin, les maisons de vacances alternent longues absences et semaines très occupées. Un robinet laissé ouvert dans une maison vide peut couler des semaines. Du côté de La Roche-Bernard et d'Allaire, l'assainissement individuel est courant dans les hameaux."],
  "pannes": ["Petites salles de bain à réaménager", "Remise en eau des maisons de vacances", "Assainissement individuel des maisons isolées"]},
]

# ------------------------------------------------------------------ chaque commune, avec ses mots (voir local.py)
LOCAL = {'pannes': {'epoque': ['Tuyaux de plusieurs époques à raccorder proprement', "Vannes d'arrêt bloquées et vieilles évacuations", 'Fuites sous la dalle ou dans le jardin', "Joints, chasses d'eau et groupes de sécurité"],
  'immeuble': 'Fuites entre deux étages', 'mer': 'Robinets et raccords rongés par le sel', 'campagne': 'Tuyaux gelés dans un garage ou une dépendance'},
 'cas': ['une fuite', 'un WC bouché', 'un chauffe-eau en panne', 'un évier qui refoule', 'un robinet qui goutte'],
 'epoque': ['Les tuyaux y ont été refaits par morceaux, avec du cuivre, du PVC et parfois encore du plomb. Avant de réparer, on regarde ce qui est raccordé à quoi.',
            "Beaucoup ont encore leurs premières évacuations et des vannes que personne n'a tournées depuis longtemps. On les essaie doucement avant de compter dessus.",
            'Les canalisations passent souvent dans la dalle ou sous le jardin. Quand le compteur tourne sans raison, on cherche la fuite avant de casser.',
            "L'installation est encore jeune. Les pannes viennent plutôt des joints, du groupe de sécurité ou d'un mécanisme de chasse, et la réparation est souvent courte."],
 'aussi': ["des réseaux refaits par morceaux, où l'on trouve parfois encore du plomb.", "des vannes d'origine qui ne ferment plus toujours.", 'des tuyaux dans la dalle, où une fuite se cherche avant de casser.', 'une installation récente, où un joint ou un mécanisme suffit souvent.'],
 'immeuble': "Il y a aussi beaucoup d'appartements. En cas de fuite, prévenez vite le voisin du dessous et le syndic : la colonne d'eau est commune, et il faut parfois la couper pour tout l'immeuble.",
 'mer': "Au bord de la mer, le sel ronge les robinets extérieurs, les colliers et les raccords. Et dans une maison fermée l'hiver, une petite fuite peut couler longtemps : coupez l'eau avant de partir."}
# Accueil : un lieu et une phrase par secteur.
ICI = {'vannes': "Dans le centre, les tuyaux font des détours derrière les pans de bois. On cherche la fuite avant d'ouvrir un mur.",
 'auray': "Près de la mer, le sel ronge les robinets du jardin. Et le chauffe-eau souffre quand toute la famille arrive l'été.",
 'lorient': "Dans les immeubles d'après-guerre, les colonnes d'eau ont souvent le même âge. Dans les pavillons, la fuite se cache sous le jardin.",
 'pontivy': "Vers Gourin, il gèle assez pour fendre un tuyau dans une grange. On répare, puis on isole pour l'hiver d'après.",
 'ploermel': "Au bord de l'Oust, l'eau peut remonter par la douche quand il pleut fort. Un clapet bien posé l'en empêche.",
 'questembert': 'Les maisons en pierre ont été agrandies par morceaux, et la tuyauterie aussi. On démêle tout ça et on vous explique.'}

# L'artisan. À remplir : le bloc « Qui vient chez vous » apparaît tout seul sur l'accueil et la page de présentation.
# "photo" est le nom d'une image de assets/img, déclarée dans data/images.json.
ARTISAN = {"prenom": "", "commune": "", "depuis": "", "photo": "", "mot": ""}

# ------------------------------------------------------------------ confiance
TOUJOURS = [
    ("Le prix avant les travaux", "Le plombier regarde, explique ce qu'il a trouvé et donne un montant. Vous dites oui ou non."),
    ("Un devis écrit au-delà de 150 €", "Vous le recevez avant le début des travaux et vous avez le temps de le lire."),
    ("La réparation qui suffit", "Si un joint règle le problème, on change le joint. Si l'appareil est à remplacer, on vous montre pourquoi."),
    ("Un logement respecté", "Sols et meubles protégés, ouvertures limitées, pièce nettoyée avant de partir."),
    ("Une facture détaillée", "Pièces, main-d'œuvre et origine de la panne, pour vous et pour votre assureur."),
    ("Le même numéro ensuite", "Un doute, une question deux semaines plus tard : c'est la même entreprise qui répond."),
]
JAMAIS = ["Vous faire payer avant que le travail soit fait.", "Vous faire signer dans la précipitation.",
          "Casser un mur sans vous avoir montré pourquoi.", "Remplacer un appareil qui se répare.",
          "Envoyer quelqu'un sans vous dire qui vient."]
ETAPES = [
    ('Vous appelez', 'Racontez-nous ce qui se passe, avec vos mots. On vous dit quoi couper tout de suite et quand on peut venir.'),
    ('On vient chez vous', 'On vous donne une heure. Si on a du retard, on vous prévient.'),
    ('On regarde et on vous dit le prix', "Vous savez ce qui est en panne et combien ça coûte. Si c'est non, on ne touche à rien."),
    ('On répare et on nettoie', "On fait couler l'eau devant vous, on range, et vous avez la facture pour votre assurance."),
]
CHANTIERS = [
    ("ch-sdb", "Salle de bain refaite entièrement", "Murs mis à nu, réseaux repris, puis douche ouverte, vasque suspendue et miroir éclairé.", "renovation-salle-de-bain"),
    ("ch-douche", "Douche à l'italienne", "L'ancien receveur carrelé laisse place à une douche de plain-pied avec paroi vitrée.", "renovation-salle-de-bain"),
    ("ch-wc", "WC et lave-mains", "Un WC et un lavabo anciens remplacés, avec un meuble et des murs clairs.", "installation-sanitaire"),
    ("ch-chauffe-eau", "Chauffe-eau remplacé", "Un ballon en fin de vie changé pour un neuf, au même emplacement.", "chauffe-eau"),
    ("ch-panneaux", "Douche habillée de panneaux", "Des panneaux muraux à la place du carrelage : moins de joints, moins d'entretien.", "renovation-salle-de-bain"),
    ("ch-vasque", "Meuble double vasque", "Deux vasques posées sur un meuble à tiroirs, raccordées sur une seule évacuation.", "installation-sanitaire"),
]

# ------------------------------------------------------------------ questions
FAQ = [
 ("Prix et devis", [
    ("Combien coûte une intervention ?", "Cela dépend de la panne, de l'accès et des pièces. Notre page tarifs donne des prix de départ indicatifs. Le montant exact vous est annoncé sur place, après le diagnostic et avant les travaux."),
    ("Le devis est-il gratuit ?", "Oui, et il ne vous engage à rien. Pour un dépannage, le prix est donné sur place. Pour des travaux, vous recevez un devis écrit et détaillé."),
    ("Est-ce plus cher le soir ou le week-end ?", "Un supplément peut s'appliquer. Il est compris dans le prix annoncé avant de commencer, jamais découvert sur la facture."),
    ("Les prix changent-ils selon la commune ?", "Le prix dépend d'abord de la panne et des travaux. S'il y a des frais de déplacement, ils sont annoncés dès l'appel.")]),
 ("Urgence et délais", [
    ("En combien de temps arrivez-vous ?", "Cela dépend de votre commune et de l'heure. Nous préférons vous donner un délai réaliste au téléphone qu'une promesse affichée sur un site."),
    ("Répondez-vous le week-end ?", "Oui, 7 jours sur 7, soirée comprise."),
    ("Où se trouve mon robinet d'arrêt général ?", "Près du compteur : placard technique, cave, garage, sous l'évier ou dans un regard dehors. En appartement, il est parfois sur le palier. Notre guide vous aide à le trouver avant d'en avoir besoin."),
    ("Que faire en vous attendant ?", "Coupez l'eau, puis l'électricité si l'eau approche des prises. Épongez et prenez des photos. La page urgence donne les gestes pour chaque situation.")]),
 ("Qui sommes-nous", [
    ("Qui vient chez moi ?", "Nous, pas un sous-traitant trouvé au dernier moment. On vous dit à l'avance qui vient et vers quelle heure."),
    ("Êtes-vous assurés ?", "Oui : assurance décennale et responsabilité civile professionnelle. Demandez l'attestation avant les travaux, c'est votre droit et nous vous l'envoyons."),
    ("Vous venez jusque chez moi ?", "Oui, partout dans le Morbihan, au bourg comme dans les villages. Pour les îles, tout dépend du bateau et de la météo : appelez, on cale une date ensemble."),
    ("Et s'il y a un souci après ?", f"Vous rappelez le {TEL_AFFICHE}. C'est nous qui répondons, et c'est nous qui revenons.")]),
 ("Assurance", [
    ("Votre facture convient-elle à mon assureur ?", "Elle indique l'origine de la panne, les pièces et la main-d'œuvre. Nos factures ont déjà été prises en charge par de nombreux assureurs. La décision dépend toujours de votre contrat."),
    ("Quel délai pour déclarer un dégât des eaux ?", "Cinq jours ouvrés à partir du moment où vous l'avez constaté."),
    ("La recherche de fuite est-elle remboursée ?", "Souvent, quand la fuite a causé un dégât des eaux. Vérifiez cette garantie dans votre contrat habitation.")]),
 ("Travaux et matériel", [
    ("Puis-je fournir mon propre matériel ?", "Oui. Envoyez-nous la référence avant l'intervention, pour vérifier qu'elle convient à votre installation."),
    ("Réparer ou remplacer mon chauffe-eau ?", "On répare si la cuve est saine et qu'une seule pièce est en panne. On remplace si la cuve est percée ou si les pannes s'enchaînent."),
    ("Utilisez-vous des produits chimiques pour déboucher ?", "Non. Nous retirons le bouchon à la pompe ou au furet, sans abîmer les tuyaux.")]),
]

# ------------------------------------------------------------------ guides
GUIDES = [
 {"slug": "couper-l-eau", "titre": "Trouver et fermer son robinet d'arrêt général", "photo": "tuyaux", "alt": "Des vannes grises sur un mur de briques", "min": 3,
  "desc": "Où chercher le robinet d'arrêt général en maison et en appartement, comment le fermer et que faire s'il est bloqué.",
  "chapo": "C'est le geste qui sauve un parquet. Prenez cinq minutes aujourd'hui pour le repérer : le jour d'une fuite, vous n'aurez pas le temps de chercher.",
  "sections": [("Dans une maison", ["Commencez par le compteur. Il se trouve souvent dans un regard près de la limite de propriété, sous une plaque en fonte ou en plastique. Le robinet est juste après, côté maison. Il y en a parfois un second à l'entrée du tuyau dans le garage, la cave ou le cellier."], []),
               ("Dans un appartement", ["Regardez sous l'évier, dans les WC, derrière une trappe de la salle de bain, puis dans le placard technique du palier. Dans les immeubles anciens, une seule vanne peut couper toute la colonne : demandez au syndic où elle est et qui a le droit de la fermer."], []),
               ("Le fermer correctement", [], ["Robinet à volant : tournez dans le sens des aiguilles d'une montre, sans forcer à la fin.", "Vanne à levier : un quart de tour, le levier se met en travers du tuyau.", "Ouvrez ensuite un robinet de l'évier. Si l'eau s'arrête après quelques secondes, c'est le bon."]),
               ("S'il est bloqué", ["N'insistez pas à la pince : un vieux robinet peut casser et transformer une petite fuite en grosse. Fermez le robinet de l'appareil concerné s'il en a un, ou celui qui est avant le compteur si vous y avez accès, puis appelez-nous."], []),
               ("L'entretenir", ["Fermez et rouvrez-le deux fois par an. C'est ce qui l'empêche de se gripper. S'il goutte ou résiste, faites-le changer un jour calme : c'est une petite intervention."], [])]},
 {"slug": "facture-d-eau-trop-elevee", "titre": "Facture d'eau trop élevée : trouver la cause en une heure", "photo": "fuite-2", "alt": "De l'eau jaillit d'un robinet", "min": 4,
  "desc": "Le test du compteur, les WC, le groupe de sécurité, et la règle qui plafonne la facture en cas de fuite après compteur.",
  "chapo": "Avant d'imaginer une canalisation percée sous le jardin, éliminez les causes simples. Voici l'ordre dans lequel un plombier les vérifie.",
  "sections": [("Le test du compteur", ["Fermez tout, relevez les chiffres, attendez une heure et relevez de nouveau. S'ils n'ont pas bougé, votre consommation a augmenté pour une autre raison : arrosage, piscine, occupants. S'ils ont bougé, il y a une fuite."], []),
               ("Les suspects habituels", [], ["Le WC : glissez une feuille de papier sec au fond de la cuvette, contre la paroi arrière. Si elle se mouille sans chasse, le mécanisme fuit.", "Le chauffe-eau : le groupe de sécurité ne doit goutter que pendant la chauffe.", "Les robinets extérieurs et l'arrosage automatique, souvent oubliés.", "Une maison secondaire ou une dépendance où un robinet est resté ouvert."]),
               ("Intérieur ou jardin ?", ["Fermez le robinet général de la maison, puis regardez le compteur. S'il tourne encore, la fuite est entre le compteur et la maison, donc enterrée. S'il s'arrête, elle est à l'intérieur."], []),
               ("Faire plafonner la facture", ["Si votre consommation dépasse le double de la moyenne des trois années précédentes, le service d'eau doit vous prévenir. Quand la fuite se trouve sur une canalisation après compteur, vous pouvez demander le plafonnement : il faut envoyer, dans le mois qui suit l'alerte, l'attestation d'un plombier indiquant l'endroit de la fuite et la date de réparation. Les fuites de WC, de robinets, d'appareils et de chauffage sont exclues."], [])]},
 {"slug": "eau-douce-et-corrosion", "titre": "Eau douce dans le Morbihan : protéger son chauffe-eau et ses tuyaux", "photo": "chauffe-eau", "alt": "Un chauffe-eau électrique blanc", "min": 3,
  "desc": "Pourquoi l'eau peu calcaire du Morbihan use les métaux, comment contrôler l'anode et repérer une corrosion à temps.",
  "chapo": "On entend partout parler de calcaire. Chez nous, le problème est souvent l'inverse : une eau trop douce, qui ne laisse pas de traces blanches mais grignote le métal.",
  "sections": [("Pourquoi l'eau est douce ici", ["La pluie traverse du granit et du schiste, des roches qui contiennent très peu de calcaire. L'eau reste peu minéralisée et légèrement acide. Les distributeurs la corrigent, mais l'eau d'un puits ou d'un forage ne l'est pas."], []),
               ("Les signes de corrosion", [], ["Des traces bleu-vert sous un robinet : du cuivre se dissout.", "Une eau rousse le matin, surtout à l'eau chaude.", "De petits points humides sur un tuyau en cuivre, presque invisibles.", "Un raccord blanc et friable entre deux métaux différents."]),
               ("Ce que vous pouvez faire", [], ["Manœuvrez le groupe de sécurité du ballon une fois par mois.", "Laissez couler l'eau quelques secondes le matin avant de la boire, surtout dans une maison ancienne.", "Si vous avez un puits, faites analyser l'eau, acidité comprise."]),
               ("Ce que le plombier contrôle", ["L'anode du chauffe-eau, d'abord : cette tige se corrode à la place de la cuve. Une fois consommée, c'est la cuve qui rouille. Un contrôle tous les deux à trois ans permet de la changer à temps.", "Il vérifie aussi que deux métaux différents ne se touchent pas sans raccord diélectrique, une cause fréquente de fuite sur les installations modifiées plusieurs fois."], []),
               ("Faut-il un adoucisseur ?", ["Presque jamais dans le Morbihan. Un adoucisseur retire le calcaire d'une eau qui n'en a pas assez, et la rend encore plus agressive. Avant d'en acheter un, regardez la dureté indiquée sur votre facture d'eau ou sur le site du ministère de la Santé."], [])]},
 {"slug": "constat-degat-des-eaux", "titre": "Dégât des eaux : déclarer sans rien oublier", "photo": "signature", "alt": "Deux personnes signent un document", "min": 4,
  "desc": "Délai de déclaration, constat amiable, photos, facture du plombier : la marche à suivre après un dégât des eaux.",
  "chapo": "L'eau est coupée, le sol est épongé. Reste le dossier. Fait dans l'ordre, il prend moins d'une heure.",
  "sections": [("Le jour même", [], ["Photographiez les dégâts et la source de la fuite, de près et de loin.", "Prévenez les voisins touchés et le syndic.", "Listez les biens abîmés et ne jetez rien.", "Notez l'heure à laquelle vous avez constaté la fuite."]),
               ("Sous cinq jours ouvrés", ["Déclarez le sinistre à votre assureur. Indiquez la date, le lieu, une description et les voisins concernés. Un appel suffit pour commencer, mais confirmez par écrit ou dans votre espace client."], []),
               ("Le constat amiable", ["Si un autre logement est touché, remplissez un constat amiable dégât des eaux avec l'occupant. Vous pouvez le demander à votre assureur ou le remplir en ligne chez la plupart d'entre eux. Décrivez ce que vous voyez, sans désigner de responsable si l'origine n'est pas encore certaine."], []),
               ("Le rôle du plombier", ["La cause de la fuite décide de la suite. Demandez une facture qui précise l'origine constatée, l'endroit exact, la réparation et la date. C'est ce que nous écrivons sur chaque facture après un sinistre."], []),
               ("Avant de repeindre", ["Attendez l'accord de l'assureur, et surtout que le mur soit sec. Un support humide fait cloquer la peinture neuve en quelques semaines."], [])]},
 {"slug": "eviter-les-arnaques", "titre": "Dépannage à domicile : cinq réflexes contre les arnaques", "photo": "devis-client", "alt": "Un plombier présente un devis à un client", "min": 3,
  "desc": "Devis écrit, SIRET, attestation d'assurance, paiement : ce qu'il faut vérifier avant de laisser un dépanneur commencer.",
  "chapo": "Ces règles valent pour nous comme pour nos confrères. Un professionnel sérieux ne se vexe jamais qu'on les applique.",
  "sections": [("1. Vérifiez qui vient", ["Demandez le nom de l'entreprise et son SIRET, puis cherchez-le sur l'annuaire officiel des entreprises. Méfiez-vous des autocollants et cartes déposés dans les halls, surtout quand ils imitent un document de la mairie."], []),
               ("2. Demandez le prix avant", [f"Le professionnel doit vous informer de ses prix avant d'intervenir. Au-delà de 150 € TTC, un devis écrit doit vous être remis avant le début des travaux. Pas de devis, pas de travaux."], []),
               ("3. Faites seulement ce qui presse", ["En urgence, il suffit d'arrêter la fuite et de sécuriser. Le remplacement complet peut attendre le lendemain et un second avis."], []),
               ("4. Gardez les pièces remplacées", ["Vous pouvez demander à les conserver. Cela suffit souvent à décourager les remplacements inutiles."], []),
               ("5. Payez à la fin, contre une facture", ["Ne réglez jamais la totalité avant que le travail soit fait. Exigez une facture détaillée, avec les pièces et la main-d'œuvre. En cas de litige, contactez le service SignalConso de la répression des fraudes."], [])]},
]
