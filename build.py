"""Construit les pages du site : python3 build.py

L'identité légale vient des variables LEGAL_NAME, LEGAL_SIREN, LEGAL_ADDRESS et LEGAL_CONTACT_EMAIL.
Les gabarits de l'accueil et des tutoriels sont dans src/, les articles dans articles.py.
"""
import hashlib
import json
import os
import re
from html import escape
from pathlib import Path

from articles import ARTICLES

NOM = os.environ["LEGAL_NAME"]
MAIL = os.environ["LEGAL_CONTACT_EMAIL"]
ADRESSE = os.environ.get("LEGAL_ADDRESS", "")
SIREN = os.environ["LEGAL_SIREN"]
SIREN = " ".join(SIREN[i:i + 3] for i in range(0, 9, 3))
MAJ = "25 décembre 2026"
JOUR = "2026-12-25"
URL = "https://lokayi.app/"
# À passer à True le jour où l'application est disponible sur les deux stores.
SORTIE = True
# Version affichée sur le site : à changer quand elle est sortie sur les deux stores.
VERSION = "1.0.2"
APPLE = "https://apps.apple.com/app/id6830664876"
GOOGLE = "https://play.google.com/store/apps/details?id=com.lokayi.app"
lien_mail = f'<a href="mailto:{MAIL}">{MAIL}</a>'
situe = f", {ADRESSE}, France" if ADRESSE else ""

PAGES = []
Path("blog").mkdir(exist_ok=True)


def v(chemin):
    """Adresse d'un fichier suivie de l'empreinte de son contenu : une nouvelle page ne s'affiche jamais avec l'ancien style."""
    return f"/{chemin}?v={hashlib.sha256(Path(chemin).read_bytes()).hexdigest()[:10]}"


def insecables(html):
    """Espaces insécables de la typographie française, dans le texte seulement."""
    return re.sub(r">[^<]+", lambda m: re.sub(r" ([:;?!»])", "\u00a0\\1", m[0]).replace("« ", "«\u00a0"), html)


def page(nom, titre, desc, corps, type_="texte", scripts=(), donnees=None, css=""):
    """type_ : « texte » met le contenu en colonne avec un titre ; « large » laisse le corps tel quel."""
    adresse = URL + ("" if nom == "index.html" else nom)
    PAGES.append(adresse)
    contenu = f'<main id="contenu">{corps}</main>' if type_ == "large" else f'<main id="contenu" class="texte">{corps if type_ == "article" else f"<h1>{titre}</h1>{corps}"}</main>'
    contenu = insecables(contenu)
    onglet = titre if "Lokayi" in titre else f"{titre} · Lokayi"
    ld = f'<script type="application/ld+json">{json.dumps(donnees, ensure_ascii=False)}</script>\n' if donnees else ""
    js = "".join(f'<script src="{v(f"assets/{s}.js")}"></script>' for s in scripts)
    Path(nom).write_text(f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{onglet}</title>
<meta name="description" content="{escape(desc)}">
<meta name="theme-color" content="#00382E">
<meta property="og:title" content="{escape(titre)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:type" content="{'article' if type_ == 'article' else 'website'}">
<meta property="og:url" content="{adresse}">
<meta property="og:image" content="{URL}assets/partage.png">
<meta property="og:locale" content="fr_FR">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{adresse}">
<link rel="icon" href="/assets/favicon.png">
<link rel="preload" href="/assets/fonts/gabarito-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/figtree-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{v("style.css")}">{css}
{ld}</head>
<body>
<a class="saut" href="#contenu">Aller au contenu</a>
<header><div class="in"><a class="lg" href="/"><img src="/assets/logo-mark.png" alt="" width="38" height="38">Lokayi</a><nav aria-label="Navigation principale"><a href="/tutoriels.html">Tutoriels</a><a href="/#locataires">Locataires</a><a href="/blog.html">Blog</a><a href="/support.html">Aide</a></nav><a class="bt l" href="/#acces">Demander un accès</a></div></header>
{contenu}
<footer class="band" style="padding-block:36px"><div class="in"><div><b style="font:800 24px Gabarito,sans-serif;color:#fff">Lokayi</b><br>Gérez. Payez. Habitez.<br><small>Application : version {VERSION}</small></div><nav aria-label="Informations légales"><a href="/support.html">Aide et contact</a><a href="/confidentialite.html">Confidentialité</a><a href="/conditions.html">Conditions</a><a href="/suppression-compte.html">Supprimer mon compte</a><a href="/mentions-legales.html">Mentions légales</a></nav></div></footer>
{js}</body>
</html>
""", encoding="utf-8")


DESSINS = json.loads(Path("src/dessins.json").read_text(encoding="utf-8"))


def cartes(n, niveau="h3"):
    return "".join(
        f'<a href="/{a[0]}"><svg viewBox="0 0 380 220" aria-hidden="true"><rect width="380" height="220" fill="{d[2]}"/>{d[3]}</svg><{niveau} class="h3">{d[0]}</{niveau}><p>{d[1]}</p></a>'
        for a, d in list(zip(ARTICLES, DESSINS))[:n])


# Base qui reçoit les demandes : Prod, sauf essai (ACCES_URL et ACCES_CLE). La clé est publique, comme dans l'application.
API = json.loads(Path("src/api.json").read_text(encoding="utf-8"))
api_url, api_cle = os.environ.get("ACCES_URL", API["url"]), os.environ.get("ACCES_CLE", API["cle"])
INTRO = (f'Installez Lokayi depuis l\'<a href="{APPLE}">App Store</a> ou <a href="{GOOGLE}">Google Play</a>, et demandez votre accès ici.' if SORTIE
         else "Lokayi arrive bientôt sur l'App Store et Google Play. Demandez votre accès dès maintenant.")
ACCES = (Path("src/acces.html").read_text(encoding="utf-8").replace("@INTRO@", INTRO)
         .replace("@URL@", api_url).replace("@CLE@", api_cle))

TUTOS = json.loads(Path("src/tutoriels.json").read_text(encoding="utf-8"))
STORES = f'<div class="vers"><a class="bt" href="{APPLE}">Installer sur iPhone</a><a class="bt v" href="{GOOGLE}">Installer sur Android</a><span class="gris">Version {VERSION}</span></div>' if SORTIE else ""
accueil = (Path("src/accueil.html").read_text(encoding="utf-8").replace("@CARTES@", cartes(3)).replace("@ACCES@", ACCES)
           .replace("@VERSION@", VERSION).replace("@STORES@", STORES)
           .replace("@NP@", str(len(TUTOS["p"]))).replace("@NL@", str(len(TUTOS["l"]))))
page("index.html", "Lokayi : gestion locative en Côte d'Ivoire",
     "Suivez les loyers, éditez les quittances et échangez avec vos locataires depuis votre téléphone. Pour les propriétaires et locataires de Côte d'Ivoire.",
     accueil, "large", ("ecrans", "accueil", "acces"),
     {"@context": "https://schema.org", "@graph": [
         {"@type": "Organization", "@id": URL + "#org", "name": "Lokayi", "url": URL, "logo": URL + "assets/logo-mark.png", "email": MAIL},
         {"@type": "WebSite", "name": "Lokayi", "url": URL, "inLanguage": "fr", "publisher": {"@id": URL + "#org"}}]})

etapes = "".join(
    f'<div><h3>{t}</h3>' + "".join(f'<details><summary>{c}</summary><ol>{"".join(f"<li>{e}</li>" for e in es)}</ol></details>' for c, es in TUTOS[k]) + "</div>"
    for k, t in (("p", "Propriétaire"), ("l", "Locataire")))
page("tutoriels.html", "Apprendre à utiliser Lokayi",
     "Tutoriels pas à pas : ajouter un immeuble, inviter un locataire, corriger une invitation, valider un loyer, signer une quittance, payer d'avance ou signaler une panne.",
     Path("src/tutoriels.html").read_text(encoding="utf-8")
     + f'<section class="band"><div class="in"><h2>Toutes les étapes par écrit</h2><div class="tlst">{etapes}</div><p class="gris" style="margin-top:34px">Écrans redessinés d\'après l\'application. Les noms, les numéros et les montants sont des exemples.</p></div></section>',
     "large", ("ecrans", "voix", "tutoriels", "mobile"), css=f'<link rel="stylesheet" href="{v("tutoriels.css")}">')

page("blog.html", "Louer en Côte d'Ivoire, sans se tromper",
     "Avance et caution, quittance, bail, état des lieux, loyer en retard : des réponses courtes et des modèles à copier pour louer en Côte d'Ivoire.",
     f'<section class="band nuit"><div class="in"><h1>Louer en Côte d\'Ivoire, sans se tromper</h1><p style="margin-top:18px;font-size:19px;color:#CFE6DF">Des réponses courtes, des modèles à copier et des calculs déjà faits.</p></div></section><section class="band"><div class="in"><div class="bl" style="margin-top:0">{cartes(6, "h2")}</div></div></section>',
     "large")

for nom, titre, desc, corps, source in ARTICLES:
    page(nom, titre, desc,
         f'<p style="margin:0 0 18px"><a href="/blog.html">← Tous les articles</a></p><article><h1>{titre}</h1>{corps}<p style="margin-top:28px"><a class="bt" href="/#acces">Découvrir Lokayi</a></p><p class="fin-art">Mis à jour le {MAJ}. {source}</p></article>',
         "article", ("avance",) if "avance" in nom else (),
         {"@context": "https://schema.org", "@type": "Article", "headline": titre, "description": desc, "inLanguage": "fr",
          "datePublished": JOUR, "dateModified": JOUR, "image": URL + "assets/partage.png", "mainEntityOfPage": URL + nom,
          "author": {"@type": "Organization", "name": "Lokayi", "url": URL}, "publisher": {"@type": "Organization", "name": "Lokayi", "url": URL}})

page("confidentialite.html", "Politique de confidentialité",
     "Quelles données Lokayi utilise, pourquoi, combien de temps et comment exercer vos droits.", f"""
<p class="maj">Mise à jour : {MAJ}</p>
<p>Cette page explique quelles données l'application Lokayi utilise et pourquoi. Le responsable du traitement est {NOM}{situe}. Contact : {lien_mail}.</p>
<h2>Données utilisées</h2>
<table><thead><tr><th>Données</th><th>Pourquoi</th></tr></thead><tbody>
<tr><td>Nom, prénom, numéro de téléphone, adresse e-mail si vous la donnez, photo de profil facultative</td><td>Créer le compte, vous connecter, vous identifier auprès de votre propriétaire ou locataire</td></tr>
<tr><td>Immeubles, logements, loyers, locations, paiements déclarés, références des moyens de paiement du propriétaire</td><td>Suivre les loyers et éditer les quittances</td></tr>
<tr><td>Messages écrits et vocaux, photos, demandes d'intervention</td><td>Permettre les échanges entre propriétaire et locataire</td></tr>
<tr><td>Signalements : personne ou message signalé, motif et précisions</td><td>Examiner les abus et protéger les utilisateurs</td></tr>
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
<h2>Usages interdits</h2><p>Il est interdit d'usurper une identité, de créer de faux justificatifs, ou de chercher à accéder aux données d'autrui.</p>
<h2>Règles de la messagerie</h2><p>Aucune tolérance n'est accordée aux contenus et comportements suivants :</p><ul><li>menaces, insultes, harcèlement ou intimidation ;</li><li>propos haineux ou discriminatoires ;</li><li>contenus violents, choquants ou à caractère sexuel, et tout contenu mettant en danger un mineur ;</li><li>arnaques, fausses informations et contenus illégaux ;</li><li>diffusion d'informations ou de photos privées sans accord.</li></ul>
<p><b>Signaler :</b> dans une conversation, touchez le menu en haut à droite, ou appuyez longuement sur le message. <b>Bloquer :</b> le même menu coupe les messages avec une personne ; les loyers, les quittances et les demandes continuent. Vous pouvez aussi écrire à {lien_mail}.</p>
<p>Nous examinons chaque signalement, si possible sous 24 heures. Nous pouvons retirer un contenu et suspendre ou fermer le compte de son auteur.</p>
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
<p>Pour apprendre à utiliser l'application, suivez les <a href="/tutoriels.html">tutoriels pas à pas</a>.</p>
<p>Une question ou un problème ? Écrivez à {lien_mail} en indiquant votre nom et, si possible, une capture d'écran.</p>
<h2>Questions fréquentes</h2>
<h3>Je ne reçois pas mon code de connexion</h3><p>Le code arrive par WhatsApp. Vérifiez le numéro et l'indicatif du pays : ce doit être le numéro de votre invitation, et WhatsApp doit y être installé. Attendez une minute avant de demander un nouveau code.</p>
<h3>Comment obtenir un accès propriétaire ?</h3><p>Faites une demande d'accès depuis l'écran de connexion de l'application. Chaque demande est étudiée avant l'activation.</p>
<h3>Je suis locataire, comment m'inscrire ?</h3><p>C'est votre propriétaire qui vous invite depuis l'application. Vous vous connectez ensuite avec le numéro WhatsApp qu'il a indiqué, et un code reçu par WhatsApp.</p>
<h3>Le locataire paie-t-il l'application ?</h3><p>Non, jamais.</p>
<h3>Puis-je payer mon loyer dans l'application ?</h3><p>Vous payez comme d'habitude, par Mobile Money ou en espèces, puis vous déclarez le paiement. Votre propriétaire le valide et la quittance est créée.</p>
<h3>Puis-je payer plusieurs mois d'avance ?</h3><p>Oui, jusqu'à 12 mois. Touchez « Payer d'avance » ou « Déclarer un paiement », puis choisissez le nombre de mois avec les boutons − et +. Vous recevez une quittance par mois.</p>
<h3>Mon locataire m'a payé directement, comment l'enregistrer ?</h3><p>Touchez « Paiements », puis « Déclarer un paiement ». Choisissez le premier mois, même passé, et le nombre de mois. Vous pouvez le faire avant que le locataire ait activé son compte.</p>
<h3>Je me suis trompé de numéro en invitant un locataire</h3><p>Ouvrez le logement et touchez « Corriger ou renvoyer ». Pour tout arrêter, touchez « Annuler l'invitation ».</p>
<h3>Je ne reçois pas les notifications</h3><p>Si elles sont désactivées, l'application vous le signale sur l'écran d'accueil. Touchez « Ouvrir les réglages », puis autorisez les notifications de Lokayi.</p>
<h3>Quelle version de l'application dois-je avoir ?</h3><p>La dernière est la version {VERSION}. Pour l'installer, ouvrez Lokayi dans l'<a href="{APPLE}">App Store</a> ou sur <a href="{GOOGLE}">Google Play</a>, puis touchez « Mettre à jour ».</p>
<h3>Comment supprimer mon compte ?</h3><p>Suivez les étapes de la page <a href="suppression-compte.html">Supprimer mon compte</a>.</p>""")

page("mentions-legales.html", "Mentions légales", "Éditeur et hébergeur du site et de l'application Lokayi.", f"""
<h2>Éditeur</h2><p>{NOM}{situe}<br>SIREN : {SIREN}<br>E-mail : {lien_mail}</p>
<p>Directeur de la publication : {NOM}.</p>
<h2>Hébergement</h2><p>Site : GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.<br>Données de l'application : Supabase, région Irlande.</p>
<h2>Données personnelles</h2><p>Ce site ne dépose aucun cookie et n'utilise aucun outil de mesure d'audience. Pour l'application, consultez la <a href="confidentialite.html">politique de confidentialité</a>.</p>""")

Path("CNAME").write_text("lokayi.app\n")
Path("robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}sitemap.xml\n")
Path("sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{p}</loc><lastmod>{JOUR}</lastmod></url>\n" for p in PAGES) + "</urlset>\n")
page("404.html", "Page introuvable", "Cette page n'existe pas ou a changé d'adresse.",
     '<p>Cette page n\'existe pas ou a changé d\'adresse.</p><p><a class="bt" href="/">Retour à l\'accueil</a></p>')
