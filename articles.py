"""Articles du blog. Les numéros d'articles renvoient au Code de la construction et de l'habitat (loi n° 2019-576)."""
CODE = "https://batirici.ci/wp-content/uploads/2025/01/Loi-n%C2%B02019-576-instituant-code-de-la-Construction-et-de-lHabitat.pdf"
SERVICE = "https://servicepublic.gouv.ci/accueil/detaildemarcheparticulier/1/432/"
SRC = f'le <a href="{CODE}">Code de la construction et de l\'habitat</a>'

ARTICLES = [
("blog/avance-et-caution.html", "Avance et caution : combien demander pour un logement ?",
 "En Côte d'Ivoire, l'avance et la caution sont limitées à deux mois de loyer chacune. Calculez le maximum pour votre logement.", f"""
<p class="chapo">Un propriétaire peut demander au maximum deux mois d'avance et deux mois de caution. Voici ce que cela donne pour votre loyer.</p>
<div class="cal"><label for="loy">Loyer mensuel, en FCFA</label><input id="loy" inputmode="numeric" value="180000"><div><span>Avance, 2 mois</span><b id="r1">360.000 FCFA</b></div><div><span>Caution, 2 mois</span><b id="r2">360.000 FCFA</b></div><div><span>Maximum à l'entrée</span><span id="r3">720.000 FCFA</span></div></div>
<h2>L'avance et la caution, ce n'est pas pareil</h2>
<p>L'avance paie les premiers mois de loyer. Avec deux mois d'avance, le locataire n'a donc pas de loyer à verser pendant les deux premiers mois.</p>
<p>La caution, que la loi appelle « dépôt de garantie », n'est pas un loyer. Le propriétaire la garde pendant toute la location. Au départ, elle sert à couvrir un impayé ou une dégradation.</p>
<h2>Ce que dit la loi</h2>
<ul><li>Pas plus de deux mois de loyer d'avance (article 415).</li><li>Pas plus de deux mois de loyer pour le dépôt de garantie (article 416).</li><li>S'il y a un dépôt de garantie, un état des lieux écrit et signé est obligatoire à l'entrée et à la sortie (article 416).</li></ul>
<h2>Quand faut-il rendre la caution ?</h2>
<p>Dans le mois qui suit la remise des clés. Le propriétaire peut retirer ce qui lui reste dû, à condition de le justifier : loyer impayé, devis ou facture de réparation, par exemple.</p>
<h2>Pour éviter les disputes</h2>
<ul><li>Écrivez l'avance et la caution sur deux lignes séparées, dans le bail et sur le reçu.</li><li>Notez la date et le moyen de paiement.</li><li>Prenez des photos du logement le jour de l'entrée.</li></ul>
<p>Dans Lokayi, le bail et l'état des lieux se rangent dans les documents du logement.</p>""",
 f'Sources : {SRC}, articles 415 et 416, et <a href="{SERVICE}">le portail du service public ivoirien</a>.'),

("blog/quittance-de-loyer.html", "Quittance de loyer : le modèle à copier",
 "Un modèle de quittance de loyer à copier, ce qu'elle doit contenir et ce que dit la loi en Côte d'Ivoire.", """
<p class="chapo">La quittance prouve que le loyer a été payé. En Côte d'Ivoire, le propriétaire doit la remettre à son locataire. En voici un modèle.</p>
<h2>Le modèle</h2>
<div class="modele"><b>QUITTANCE DE LOYER</b>
Mois : décembre 2026

Propriétaire : [nom et prénom]
Locataire : [nom et prénom]
Logement : [appartement, résidence, rue, commune, ville]

Loyer : [montant] FCFA
Charges : [montant] FCFA
Total payé : [montant] FCFA
Payé le : [date], par [Orange Money, Wave, espèces…]

Je soussigné(e) [nom du propriétaire] reconnais avoir reçu de [nom du locataire] la somme de [montant en lettres] francs CFA pour le mois indiqué ci-dessus.

Fait à [ville], le [date]
Signature</div>
<h2>Les informations à ne pas oublier</h2>
<ul><li><strong>Le mois payé.</strong> C'est lui qu'on cherche en cas de désaccord, plus que la date du paiement.</li><li><strong>Le loyer et les charges séparés.</strong> Le locataire doit savoir ce qu'il paie.</li><li><strong>Le montant vraiment reçu.</strong> Si le locataire a payé une partie, faites un reçu de cette somme et notez ce qui reste. La quittance du mois se donne quand tout est payé.</li></ul>
<h2>Et si le propriétaire ne la donne pas ?</h2>
<p>La loi oblige le propriétaire à délivrer une quittance (article 425). S'il ne le fait pas, le locataire peut prouver son paiement par tous les moyens : message de confirmation Mobile Money, relevé, témoin. Gardez donc toujours ces messages.</p>
<h2>Sans rien écrire à la main</h2>
<p>Dans Lokayi, vous validez le paiement et la quittance se crée avec l'en-tête de votre résidence. Vous la signez avec le doigt, et votre locataire la reçoit sur son téléphone.</p>""",
 f"Source : {SRC}, article 425."),

("blog/gerer-depuis-l-etranger.html", "Gérer un logement en Côte d'Ivoire depuis l'étranger",
 "À qui donner accès, comment recevoir le loyer et garder la main sur votre logement quand vous vivez loin d'Abidjan.", """
<p class="chapo">On peut très bien louer à Abidjan et vivre à Paris ou à Montréal. Le plus important est de décider qui fait quoi, et de garder une trace de tout.</p>
<h2>Choisissez une personne sur place</h2>
<p>Un proche ou une agence peut faire visiter, remettre les clés et ouvrir la porte au plombier. Écrivez ensemble ce qu'elle peut décider seule. Par exemple : une réparation jusqu'à 25.000 FCFA sans vous appeler, et votre accord au-delà.</p>
<p>Si elle doit signer le bail à votre place, donnez-lui une procuration écrite.</p>
<h2>Faites arriver le loyer directement chez vous</h2>
<p>Quand l'argent passe par plusieurs mains, personne ne sait plus qui a reçu quoi. Donnez au locataire un seul numéro ou un seul compte, le vôtre. La personne sur place s'occupe du logement, pas de la caisse.</p>
<h2>Demandez des photos</h2>
<ul><li>À l'entrée et à la sortie du locataire, pièce par pièce.</li><li>Avant et après chaque réparation, avec la facture.</li><li>Pour chaque panne signalée, avant d'envoyer quelqu'un.</li></ul>
<h2>Fixez un rendez-vous par mois</h2>
<p>Une date suffit, par exemple le 6 si le loyer est attendu du 1 au 5. Ce jour-là, vous regardez qui a payé, vous envoyez les quittances et vous relancez les autres.</p>
<h2>Avec Lokayi</h2>
<p>Vous vous connectez avec votre numéro WhatsApp, quel que soit votre pays. Vous voyez les paiements déclarés, vous les validez et vous signez les quittances à distance. La personne sur place peut avoir un accès d'adjoint : elle voit vos logements, sans utiliser votre compte.</p>""",
 "Ces conseils sont généraux. Pour une procuration ou un litige, demandez l'avis d'un notaire ou d'un avocat."),

("blog/loyer-en-retard.html", "Loyer en retard : quoi dire, et quand",
 "Trois messages prêts à envoyer à un locataire en retard, du plus doux au plus ferme, et les erreurs à éviter.", """
<p class="chapo">La plupart des retards se règlent avec un message clair, envoyé tôt. En voici trois, du plus doux au plus ferme.</p>
<h2>Deux ou trois jours après la date : le rappel</h2>
<div class="modele">Bonjour [prénom], j'espère que vous allez bien. Sauf erreur de ma part, je n'ai pas encore reçu le loyer de [mois], soit [montant] FCFA. Si c'est déjà fait, pouvez-vous m'envoyer la confirmation ? Merci.</div>
<p>Beaucoup de retards sont de simples oublis, ou un transfert qui n'est pas arrivé. Restez cordial.</p>
<h2>Une semaine après : la date précise</h2>
<div class="modele">Bonjour [prénom], le loyer de [mois] ([montant] FCFA) reste à payer. Pouvez-vous me dire quel jour vous pourrez le régler ? Si vous avez une difficulté, dites-le-moi : on peut prévoir un paiement en deux fois.</div>
<p>Une date écrite vaut mieux qu'un « bientôt ». Si vous acceptez deux paiements, notez les deux montants et les deux dates.</p>
<h2>Deux semaines après : le message ferme</h2>
<div class="modele">Bonjour [prénom], malgré mes messages du [date] et du [date], le loyer de [mois] n'est pas réglé. Il reste [montant] FCFA à payer. Merci de le verser avant le [date]. Sans réponse de votre part, je devrai vous adresser une mise en demeure.</div>
<h2>Les erreurs à éviter</h2>
<ul><li><strong>Menacer, couper l'eau ou changer la serrure.</strong> Vous vous mettez en tort, même si le loyer est dû.</li><li><strong>Attendre trois mois.</strong> Plus la somme grandit, plus elle est difficile à rattraper.</li><li><strong>Tout régler au téléphone.</strong> Après un appel, résumez par écrit ce qui a été convenu.</li></ul>
<h2>Si rien ne bouge</h2>
<p>Rassemblez le bail, les quittances déjà données et vos messages, puis demandez conseil à un commissaire de justice ou à un avocat. La loi prévoit que le loyer se paie chaque mois, à la date écrite dans le bail (article 422) : vérifiez que cette date y figure.</p>
<p>Dans Lokayi, chaque mois est marqué payé, payé en partie ou en retard. Vous savez tout de suite qui relancer, et de combien.</p>""",
 f"Source : {SRC}, article 422. Les délais des messages sont des conseils, pas une règle légale."),

("blog/etat-des-lieux.html", "L'état des lieux, pièce par pièce",
 "La liste à suivre pour un état des lieux d'entrée et de sortie, avec ce que dit la loi en Côte d'Ivoire.", """
<p class="chapo">L'état des lieux décrit le logement le jour où le locataire arrive, puis le jour où il part. En comparant les deux, on sait qui doit payer quoi.</p>
<h2>Est-ce obligatoire ?</h2>
<p>Oui. Le propriétaire doit le faire avec le locataire, au début et à la fin du bail (article 427). S'il y a une caution, il doit être écrit et signé par les deux, au plus tard le jour de l'entrée (article 416).</p>
<h2>À noter partout</h2>
<ul><li>L'état des murs, du sol et du plafond : neuf, bon, usé, abîmé.</li><li>Les portes, les serrures et les fenêtres : est-ce que tout ferme ?</li><li>Les prises, les interrupteurs et les ampoules : essayez-les un par un.</li></ul>
<h2>Pièce par pièce</h2>
<table><tbody><tr><th>Entrée et salon</th><td>Serrure principale, nombre de clés remises, climatiseur ou ventilateur, traces au mur</td></tr><tr><th>Chambres</th><td>Placards, moustiquaires, climatiseur, humidité</td></tr><tr><th>Cuisine</th><td>Évier, robinet, fuite sous l'évier, plan de travail, meubles</td></tr><tr><th>Salle d'eau et toilettes</th><td>Chasse d'eau, douche, évacuation, joints, chauffe-eau</td></tr><tr><th>Extérieur</th><td>Balcon, cour, portail, éclairage, place de parking</td></tr><tr><th>Compteurs</th><td>Numéro et relevé du compteur d'eau et d'électricité, avec une photo</td></tr></tbody></table>
<h2>Trois réflexes utiles</h2>
<ul><li><strong>Faites-le de jour</strong>, quand le logement est vide.</li><li><strong>Prenez des photos</strong>, une vue large et une vue de près pour chaque défaut.</li><li><strong>Signez chaque page</strong> tous les deux, et gardez chacun un exemplaire.</li></ul>
<p>Dans Lokayi, le document se range avec le bail, dans le dossier du logement. Vous le retrouvez le jour du départ, même des années après.</p>""",
 f"Source : {SRC}, articles 416 et 427."),

("blog/bail-d-habitation.html", "Bail d'habitation : ce qu'il faut écrire",
 "Bail écrit, enregistrement, caution, augmentation de loyer, préavis : l'essentiel avant de signer en Côte d'Ivoire.", """
<p class="chapo">En Côte d'Ivoire, le bail d'habitation doit être écrit et enregistré auprès des impôts. Voici ce qu'il est utile d'y mettre avant de signer.</p>
<h2>Les informations de base</h2>
<ul><li>Le nom, le numéro de pièce d'identité et le téléphone du propriétaire et du locataire.</li><li>L'adresse exacte, le nombre de pièces et les équipements fournis.</li><li>La date d'entrée et la durée. Le bail peut aussi être à durée indéterminée (article 414).</li></ul>
<h2>L'argent</h2>
<ul><li><strong>Le loyer et la date de paiement.</strong> Il se paie chaque mois, à la date écrite dans le bail (article 422).</li><li><strong>Les charges.</strong> Si elles sont comprises dans le loyer, le locataire doit en connaître le détail et le total (article 417).</li><li><strong>L'avance et la caution.</strong> <a href="/blog/avance-et-caution.html">Deux mois maximum pour chacune</a>.</li></ul>
<h2>L'augmentation du loyer</h2>
<p>Le loyer peut être révisé tous les trois ans, à la hausse comme à la baisse (article 423). Il faut prévenir l'autre au moins trois mois avant (article 424).</p>
<h2>L'enregistrement</h2>
<p>Le bail doit être enregistré auprès de l'administration fiscale. Le propriétaire remet ensuite au locataire un exemplaire de l'acte d'enregistrement, dans les trente jours (article 414).</p>
<h2>La fin du bail</h2>
<p>Un bail qui arrive à son terme se renouvelle en principe tout seul, aux mêmes conditions (article 439). Un propriétaire qui veut reprendre son logement pour y habiter ou y loger sa famille doit prévenir au moins trois mois avant (article 440).</p>
<h2>À joindre au bail</h2>
<p>Ajoutez l'<a href="/blog/etat-des-lieux.html">état des lieux</a> et la copie des pièces d'identité. Rangez le tout au même endroit : dans Lokayi, chaque logement a son dossier de documents.</p>""",
 f"Source : {SRC}, articles 414 à 440. Pour une situation particulière, demandez l'avis d'un notaire ou d'un avocat."),
]
