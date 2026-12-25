"""Construit les pages du site : python3 build.py

L'identité légale vient des variables LEGAL_NAME, LEGAL_SIREN, LEGAL_ADDRESS et LEGAL_CONTACT_EMAIL.
"""
import os
from pathlib import Path

NOM = os.environ["LEGAL_NAME"]
MAIL = os.environ["LEGAL_CONTACT_EMAIL"]
ADRESSE = os.environ.get("LEGAL_ADDRESS", "")
SIREN = os.environ["LEGAL_SIREN"]
SIREN = " ".join(SIREN[i:i + 3] for i in range(0, 9, 3))
MAJ = "25 décembre 2026"
URL = "https://xsma-l.github.io/lokayi-site/"
lien_mail = f'<a href="mailto:{MAIL}">{MAIL}</a>'
situe = f", {ADRESSE}, France" if ADRESSE else ""

PAGES = []


def page(nom, titre, desc, corps, accueil=False):
    PAGES.append("" if accueil else nom)
    contenu = corps if accueil else f'<main class="texte"><h1>{titre}</h1>{corps}</main>'
    onglet = titre if accueil else f"{titre} · Lokayi"
    Path(nom).write_text(f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{onglet}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0A6E5C">
<meta property="og:title" content="{onglet}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<link rel="canonical" href="{URL}{'' if accueil else nom}">
<link rel="icon" href="assets/favicon.png">
<link rel="preload" href="assets/titres.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="entete"><a class="marque" href="index.html"><img src="assets/logo-mark.png" alt="" width="36" height="36">Lokayi</a>
<nav><a href="index.html#fonctions">L'application</a><a href="support.html">Aide</a></nav></header>
{contenu}
<footer><div class="large pied"><p><strong>Lokayi</strong><br>Gérez. Payez. Habitez.</p>
<nav aria-label="Informations légales"><a href="confidentialite.html">Confidentialité</a><a href="conditions.html">Conditions d'utilisation</a><a href="suppression-compte.html">Supprimer mon compte</a><a href="support.html">Aide et contact</a><a href="mentions-legales.html">Mentions légales</a></nav></div></footer>
</body>
</html>
""", encoding="utf-8")


ACCUEIL = """
<main>
<section class="hero large">
<div><h1>Fini le cahier de loyers.</h1>
<p class="chapeau">Lokayi réunit vos immeubles, vos loyers et vos quittances sur votre téléphone. Vous et votre locataire voyez la même chose.</p>
<p class="actions"><a class="bouton" href="#acces">Demander mon accès</a><a class="bouton vide" href="#etapes">Voir comment ça marche</a></p>
<p class="note">Gratuit pour les locataires, toujours.</p></div>
<div class="quittance" role="img" aria-label="Exemple de quittance de loyer de 250.000 FCFA pour Saly Résidence, avec tampon et signature">
<div class="q-tete"><b>Saly Résidence</b><span>Cocody, Abidjan</span></div>
<p class="q-titre">Quittance de loyer</p><p class="q-mois">Décembre 2026</p>
<dl><div><dt>Locataire</dt><dd>Awa Koné</dd></div><div><dt>Logement</dt><dd>Appartement A2</dd></div><div><dt>Loyer</dt><dd>235.000 FCFA</dd></div><div><dt>Charges</dt><dd>15.000 FCFA</dd></div><div class="q-total"><dt>Payé</dt><dd>250.000 FCFA</dd></div></dl>
<div class="q-bas"><svg class="q-signe" viewBox="0 0 120 50" aria-hidden="true"><path d="M4 34c12-26 22-30 20-12s-8 20 4 6 14-14 14-2 8 6 14-4 8-8 10 2 10 4 16-4 14-6 34-2" fill="none" stroke="#111827" stroke-width="2" stroke-linecap="round"/></svg>
<svg class="q-tampon" viewBox="0 0 120 120" aria-hidden="true"><g fill="none" stroke="#0A6E5C"><circle cx="60" cy="60" r="56" stroke-width="3"/><circle cx="60" cy="60" r="36" stroke-width="1.5"/></g><path id="arc" d="M18 60a42 42 0 0 1 84 0" fill="none"/><text font-size="11" font-weight="700" fill="#0A6E5C" letter-spacing="1"><textPath href="#arc" startOffset="50%" text-anchor="middle">SALY RÉSIDENCE</textPath></text><text x="60" y="66" text-anchor="middle" font-size="17" font-weight="800" fill="#0A6E5C">PAYÉ</text></svg></div>
</div>
</section>
<section class="pale" id="etapes"><div class="large"><h2>Du logement à la quittance</h2>
<ol class="etapes"><li><h3>Vous ajoutez vos immeubles</h3><p>Chaque logement a son loyer, ses charges et sa date de paiement.</p></li>
<li><h3>Vous invitez votre locataire</h3><p>Il reçoit une invitation et se connecte avec un code. Aucun mot de passe à retenir.</p></li>
<li><h3>Il déclare, vous validez</h3><p>Le locataire indique son paiement Orange Money, Wave, Djamo ou en espèces. Vous confirmez, la quittance est prête.</p></li></ol></div></section>
<section class="large" id="fonctions"><h2>Tout ce qui se passe dans le logement</h2>
<div class="fonctions"><div><h3>Loyers et arriérés</h3><p>Payé, en attente ou impayé : vous le voyez mois par mois, paiements partiels compris.</p></div>
<div><h3>Quittances PDF</h3><p>Avec l'en-tête de l'immeuble, votre signature et votre tampon. Elles se partagent en un geste.</p></div>
<div><h3>Messages vocaux</h3><p>Parlez au lieu d'écrire. Les photos aussi passent dans la conversation.</p></div>
<div><h3>Demandes d'intervention</h3><p>Le locataire signale un problème avec une photo, et suit la réponse.</p></div>
<div><h3>Documents</h3><p>Baux, pièces et justificatifs rangés par logement et par locataire.</p></div>
<div><h3>Propriétaire adjoint</h3><p>Une personne de confiance suit la gestion sans utiliser votre compte.</p></div></div></section>
<section class="plein" id="acces"><div class="large"><h2>Propriétaire en Côte d'Ivoire ?</h2>
<p>Lokayi fonctionne sur invitation. Faites votre demande depuis l'application ou par e-mail, en indiquant votre nom et le nombre de logements à gérer. Chaque demande est étudiée.</p>
<p><a class="bouton clair" href="mailto:@MAIL@">Écrire pour demander un accès</a></p>
<p class="note">Locataire ? Votre propriétaire vous invite directement depuis l'application.</p></div></section>
</main>""".replace("@MAIL@", MAIL)

page("index.html", "Lokayi : gestion locative en Côte d'Ivoire",
     "Suivez les loyers, éditez les quittances et échangez avec vos locataires depuis votre téléphone. Pour les propriétaires et locataires de Côte d'Ivoire.",
     ACCUEIL, accueil=True)

page("confidentialite.html", "Politique de confidentialité",
     "Quelles données Lokayi utilise, pourquoi, combien de temps et comment exercer vos droits.", f"""
<p class="maj">Mise à jour : {MAJ}</p>
<p>Cette page explique quelles données l'application Lokayi utilise et pourquoi. Le responsable du traitement est {NOM}{situe}. Contact : {lien_mail}.</p>
<h2>Données utilisées</h2>
<table><thead><tr><th>Données</th><th>Pourquoi</th></tr></thead><tbody>
<tr><td>Nom, prénom, numéro de téléphone, adresse e-mail si vous la donnez, photo de profil facultative</td><td>Créer le compte, vous connecter, vous identifier auprès de votre propriétaire ou locataire</td></tr>
<tr><td>Immeubles, logements, loyers, locations, paiements déclarés, références des moyens de paiement du propriétaire</td><td>Suivre les loyers et éditer les quittances</td></tr>
<tr><td>Messages écrits et vocaux, photos, demandes d'intervention</td><td>Permettre les échanges entre propriétaire et locataire</td></tr>
<tr><td>Documents déposés, quittances, signature et logo du propriétaire</td><td>Classer les pièces de la location et produire les quittances</td></tr>
<tr><td>Identifiant de notification de l'appareil</td><td>Envoyer les alertes que vous avez acceptées</td></tr>
</tbody></table>
<p>L'application ne traite aucun paiement et ne connaît ni votre carte bancaire ni le code de votre compte Mobile Money. Elle n'utilise pas votre position, n'affiche aucune publicité et ne vous suit pas dans d'autres applications.</p>
<h2>Autorisations du téléphone</h2>
<p>Le micro sert aux messages vocaux. L'appareil photo et les photos servent à joindre une image. Chaque accès est demandé au moment utile et peut être retiré dans les réglages du téléphone.</p>
<h2>Bases légales</h2>
<p>Ces données sont nécessaires au service que vous utilisez. Les notifications reposent sur votre accord. La sécurité du service repose sur notre intérêt légitime.</p>
<h2>Qui voit vos données</h2>
<ul><li>Le propriétaire voit les données de ses locataires liées à la location. Son adjoint les consulte aussi.</li><li>Le locataire voit les informations de son logement, ainsi que le nom, la photo et les moyens de paiement de son propriétaire.</li><li>L'administrateur de Lokayi voit les comptes, les immeubles et les locations, pour l'assistance et la gestion des accès.</li></ul>
<p>Vos données ne sont ni vendues ni louées. Des prestataires techniques les traitent pour notre compte :</p>
<ul><li>Supabase : base de données, fichiers et connexion, hébergés en Irlande ;</li><li>Resend : envoi du code de connexion par e-mail, pour les comptes qui se connectent ainsi ;</li><li>Expo, Apple et Google : acheminement des notifications ;</li><li>Meta (WhatsApp) : envoi du code de connexion par WhatsApp.</li></ul>
<p>Certains de ces prestataires sont situés hors de l'Union européenne. Ces transferts sont encadrés par les clauses contractuelles types ou un mécanisme équivalent.</p>
<h2>Durée de conservation</h2>
<ul><li>Vos données sont gardées tant que votre compte existe, même fermé.</li><li>Si vous supprimez votre compte, vos données personnelles sont effacées. Les paiements et quittances restent accessibles à l'autre partie de la location, qui en a besoin comme justificatifs.</li><li>Des copies de sauvegarde techniques peuvent subsister pendant une durée limitée avant d'être écrasées.</li></ul>
<h2>Vos droits</h2>
<p>Vous pouvez demander l'accès à vos données, leur correction, leur effacement, leur copie ou la limitation de leur usage, et vous opposer à un traitement. Écrivez à {lien_mail} : une réponse vous est donnée sous un mois. La <a href="suppression-compte.html">suppression du compte</a> se fait aussi directement dans l'application.</p>
<p>Vous pouvez saisir l'autorité de protection des données : l'ARTCI en Côte d'Ivoire, la CNIL en France.</p>
<h2>Sécurité</h2>
<p>Les échanges sont chiffrés entre votre téléphone et nos serveurs. Les fichiers sont privés et chaque compte n'accède qu'à ce qui le concerne. La connexion se fait avec un code à usage unique.</p>
<h2>Mineurs</h2><p>Lokayi s'adresse aux personnes majeures.</p>
<h2>Modifications</h2><p>Toute modification importante de cette politique est signalée sur cette page.</p>""")

page("conditions.html", "Conditions d'utilisation",
     "Les règles d'utilisation de l'application Lokayi pour les propriétaires, adjoints et locataires.", f"""
<p class="maj">Mise à jour : {MAJ}</p>
<p>Ces conditions s'appliquent à toute personne qui utilise l'application Lokayi, éditée par {NOM}. En vous connectant, vous les acceptez.</p>
<h2>Le service</h2><p>Lokayi aide les propriétaires à suivre leurs logements, loyers, quittances, documents et échanges avec leurs locataires. L'application n'encaisse aucun loyer : les paiements se font en dehors, puis sont déclarés et validés dans l'application.</p>
<h2>Accès</h2><p>L'accès se fait sur invitation. Les propriétaires sont acceptés par Lokayi, les locataires et adjoints sont invités par leur propriétaire. Vous devez être majeur et donner des informations exactes. Votre code de connexion est personnel : ne le transmettez à personne.</p>
<h2>Compte propriétaire</h2><p>Le nombre de logements et la durée d'accès dépendent de ce qui a été convenu avec Lokayi. À l'échéance, les données restent consultables, mais certaines actions sont suspendues jusqu'au renouvellement. L'application est gratuite pour les locataires.</p>
<h2>Vos responsabilités</h2><ul><li>Le propriétaire est responsable de l'exactitude des loyers, des charges et des quittances qu'il édite.</li><li>Le locataire déclare uniquement des paiements réellement effectués.</li><li>Chacun respecte la loi, la vie privée des autres et les règles du bail. Le bail reste le document de référence entre les parties.</li></ul>
<h2>Usages interdits</h2><p>Il est interdit d'usurper une identité, de créer de faux justificatifs, de tenir des propos menaçants ou illicites, ou de chercher à accéder aux données d'autrui. Pour signaler un abus, écrivez à {lien_mail}. Un compte peut être suspendu en cas de manquement.</p>
<h2>Vos contenus</h2><p>Vos documents, messages et photos restent les vôtres. Vous nous autorisez seulement à les stocker et à les afficher aux personnes concernées, pour faire fonctionner le service.</p>
<h2>Disponibilité et responsabilité</h2><p>Nous faisons le nécessaire pour que le service soit disponible, sans pouvoir garantir une absence totale d'interruption. Conservez une copie de vos documents importants. Lokayi n'est pas partie au contrat de location et n'intervient pas dans les litiges entre propriétaire et locataire. Rien dans ces conditions ne limite les droits que la loi vous accorde.</p>
<h2>Fin d'utilisation</h2><p>Vous pouvez <a href="suppression-compte.html">fermer ou supprimer votre compte</a> depuis l'application. Un propriétaire doit d'abord terminer ses locations en cours.</p>
<h2>Droit applicable</h2><p>Ces conditions sont soumises au droit français, sans priver un consommateur de la protection de la loi de son pays de résidence.</p>
<h2>Contact</h2><p>{lien_mail}</p>""")

page("suppression-compte.html", "Supprimer mon compte Lokayi",
     "Comment fermer ou supprimer votre compte Lokayi, et ce qui est effacé ou conservé.", f"""
<p class="maj">Mise à jour : {MAJ}</p>
<p>Vous pouvez supprimer votre compte et vos données directement dans l'application Lokayi, ou par e-mail si vous n'y avez plus accès.</p>
<h2>Depuis l'application</h2><ol><li>Ouvrez votre <strong>profil</strong>.</li><li>Touchez <strong>Fermer ou supprimer mon compte</strong>.</li><li>Si vous le souhaitez, téléchargez d'abord votre dossier.</li><li>Choisissez <strong>Supprimer définitivement</strong> et confirmez.</li></ol>
<p>La suppression est immédiate et ne peut pas être annulée.</p>
<h2>Par e-mail</h2><p>Écrivez à {lien_mail} avec l'objet « Suppression de mon compte Lokayi », en indiquant le numéro WhatsApp ou l'adresse de votre compte. Votre demande est traitée sous 30 jours, après vérification de votre identité.</p>
<h2>Ce qui est effacé</h2><ul><li>le compte de connexion, le nom, l'e-mail, le téléphone et la photo ;</li><li>les messages écrits et vocaux, les photos et les demandes d'intervention ;</li><li>les documents que vous avez déposés ;</li><li>les notifications et les appareils enregistrés ;</li><li>pour un propriétaire : ses logements sans ancien locataire, les photos de ses immeubles et ses moyens de paiement.</li></ul>
<h2>Ce qui est conservé</h2><p>La location, ses paiements et ses quittances restent accessibles à l'autre partie, car ils lui servent de justificatifs. Ils sont détachés de votre compte. Une quittance déjà éditée garde le nom qui y figure. Quand les deux parties ont supprimé leur compte, ces éléments sont effacés à leur tour.</p>
<h2>Propriétaires</h2><p>Terminez d'abord vos locations en cours : la suppression est refusée tant qu'une location est active.</p>
<h2>Fermer sans supprimer</h2><p>La fermeture bloque l'utilisation du compte sans rien effacer. Vous pouvez toujours vous connecter pour consulter et télécharger vos documents. Pour rouvrir le compte, écrivez-nous.</p>""")

page("support.html", "Aide et contact", "Réponses aux questions fréquentes et contact de l'assistance Lokayi.", f"""
<p>Une question ou un problème ? Écrivez à {lien_mail} en indiquant votre nom et, si possible, une capture d'écran.</p>
<h2>Questions fréquentes</h2>
<h3>Je ne reçois pas mon code de connexion</h3><p>Le code arrive par WhatsApp. Vérifiez le numéro et l'indicatif du pays : ce doit être le numéro de votre invitation, et WhatsApp doit y être installé. Attendez une minute avant de demander un nouveau code.</p>
<h3>Comment obtenir un accès propriétaire ?</h3><p>Faites une demande d'accès depuis l'écran de connexion de l'application. Chaque demande est étudiée avant l'activation.</p>
<h3>Je suis locataire, comment m'inscrire ?</h3><p>C'est votre propriétaire qui vous invite depuis l'application. Vous vous connectez ensuite avec le numéro WhatsApp qu'il a indiqué, et un code reçu par WhatsApp.</p>
<h3>Le locataire paie-t-il l'application ?</h3><p>Non, jamais.</p>
<h3>Puis-je payer mon loyer dans l'application ?</h3><p>Vous payez comme d'habitude, par Mobile Money ou en espèces, puis vous déclarez le paiement. Votre propriétaire le valide et la quittance est créée.</p>
<h3>Comment supprimer mon compte ?</h3><p>Suivez les étapes de la page <a href="suppression-compte.html">Supprimer mon compte</a>.</p>""")

page("mentions-legales.html", "Mentions légales", "Éditeur et hébergeur du site et de l'application Lokayi.", f"""
<h2>Éditeur</h2><p>{NOM}{situe}<br>SIREN : {SIREN}<br>E-mail : {lien_mail}</p>
<p>Directeur de la publication : {NOM}.</p>
<h2>Hébergement</h2><p>Site : GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.<br>Données de l'application : Supabase, région Irlande.</p>
<h2>Données personnelles</h2><p>Ce site ne dépose aucun cookie et n'utilise aucun outil de mesure d'audience. Pour l'application, consultez la <a href="confidentialite.html">politique de confidentialité</a>.</p>""")

Path("robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}sitemap.xml\n")
Path("sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{URL}{p}</loc></url>\n" for p in PAGES) + "</urlset>\n")
