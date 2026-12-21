---
title: 20 Décembre
tags:
  - ChallOsint
  - Osint
  - email
  - Osint4fun
  - AdventOfOsint
order: 21
description: RETEX du challenge du 20 décembre de l'Advent Of Osint 2026 d'OSINT4Fun
---
> [!challmaker] Les Blaireaux des Légendes
## Énoncé
> Quel est le nom complet de ce lutin ?
>
> ![[20 December 2026.webp|500]]
>> *Format de réponse :* Matthieu Durandal

## Retex
Le seul indice, c'est l'adresse ==lutin_fantome@proton.me==. L'affiche précise que le lutin « se cache derrière un pseudonyme » et qu'il vit deux vies : il faut retrouver sa vraie identité, et c'est son « vrai profil » qui donnera la preuve. 
On ne doit pas contacter le suspect, donc on n'envoie jamais rien à cette adresse.

Dans un premier temps, je passe l'adresse dans [Epieos](https://epieos.com), qui cherche les comptes liés à une adresse e-mail. Il trouve un ==compte Google==, avec son identifiant (`103166710306757055846`), un lien vers son profil Google Maps et un autre vers son agenda Google.
![[20D_Epieos.webp|500]]
Mais le profil Maps et l'agenda sont vides.

Je change donc d'approche et je cherche le pseudo, `lutin_fantome`, avec [WhatsMyName](https://whatsmyname.app), qui teste un nom d'utilisateur sur des centaines de sites. Il trouve un compte ==Mastodon== : [@lutin_fantome](https://mastodon.social/@lutin_fantome).
![[20D_WhatsMyName.png|500]]

Sur le profil, il n'y a ni lien ni site, seulement quatre billets. On peut quand même noter qu'il a la même photo de profil que sur l'avis de recherche.
![[20D_Mastodon.png|500]]
J'analyse les textes, les billets et les images. Un seul billet donne des infos sur lui : « Pourquoi je reste anonyme ». 
Il y explique qu'il travaille ==le bois== « depuis plus longtemps que la moitié des lutins de l'atelier », et que le jour, il fabrique des jouets « sous mon vrai nom, avec un ==vrai site== et tout ».
![[20D_Anonyme.png|500]]

Je cherche ensuite le pseudo et ses variantes (`lutinfantome`, `lutin.fantome`…) sur d'autres réseaux sociaux, mais ça ne donne rien.

En revenant sur mastodon, j'analyse plus en détails les billets dont « Le registre des enfants sages a fuité ? ». Son image montre un terminal avec l'identifiant ==admin_polenord== et le mot de passe ==rudolph123==. 
Pendant un moment j'ai espéré que c'était aussi un potentiel pseudo sur une plateforme mais au final c'était juste un leurre.
![[20D_Registre.png|500]]

Comme je ne trouve toujours rien, je repars de l'adresse e-mail. 
Je regarde d'abord sa clé PGP, que Proton publie sur son serveur de clés. On peut l'afficher dans le terminal :
```bash
curl -s "https://api.protonmail.ch/pks/lookup?op=get&search=lutin_fantome@proton.me" | gpg --show-keys
```
`curl -s` télécharge la clé de l'adresse, et `gpg --show-keys` affiche son contenu. 
![[20D_PGP.png|500]]
La clé ne contient que l'adresse elle-même, aucun nom.

Le billet parlait d'un « vrai site », donc je cherche si l'adresse a servi à enregistrer un nom de domaine, avec le [WHOIS inversé de ViewDNS](https://viewdns.info/reversewhois/?q=lutin_fantome%40proton.me). Aucun domaine ne ressort.
![[20D_ViewDNS.png|500]]

Il reste le compte Google. J'essaie de trouver des infos dessus via les outils de Google, comme Google Docs ou Google Agenda, mais ça ne donne rien. 
Par exemple, quand on partage un document avec l'adresse, Google affiche seulement l'adresse tapée.
![[20D_Docs.png|500]]

À ce moment-là, je n'ai plus de piste. 
Le ==helper du challenge==, un assistant intégré à la page du challenge, devient accessible le 21 au matin. Je lui explique ce que j'ai déjà trouvé, et il me répond que les traces publiques du compte Google ne révèlent pas son ==adresse e-mail principale==, mais que ==certaines interfaces de Google== la montrent.
![[20D_Helper_1.png|500]]
Son deuxième indice précise lesquelles : les ==écrans d'invitation==, où l'on invite quelqu'un en tapant son adresse e-mail.
![[20D_Helper_2.png|500]]
L'adresse Proton n'est donc qu'une [adresse secondaire](https://support.google.com/accounts/answer/176347) du compte Google, et son adresse principale est ailleurs.

J'apprends alors l'existence de ==Google Tag Manager==, dont l'écran d'invitation affiche l'adresse principale d'un compte. 
Avec un compte Google, on crée un conteneur Tag Manager (gratuit), puis on va dans Administration > Gestion des utilisateurs > « + » > Ajouter des utilisateurs.

On y tape l'adresse du lutin puis Google remplace la pastille par l'adresse principale du compte, ==gaspardsap@gmail.com==. 
Il faut ensuite fermer avec la croix, ==sans jamais cliquer sur « Inviter »== : ça enverrait une invitation au suspect, ce que l'énoncé interdit.
![[20D_TagManager.png|500]]
Comme outil alternatif, [gmail-analytics-check](https://github.com/osint-mindset/gmail-analytics-check) fait la même chose en ligne de commande, en passant par Google Analytics.

Je repasse ce Gmail dans Epieos. On retrouve le ==même identifiant== Google que pour l'adresse Proton : c'est bien le même compte. Le profil Maps est le même, donc toujours vide. 
Par contre, Epieos trouve aussi un compte ==Gravatar==, un service qui associe un profil public à une adresse e-mail.
![[20D_Epieos_Gmail.webp|500]]

Les infos du Gravatar sont floutées sur Epieos. Pour trouver le profil, on calcule l'[empreinte SHA-256 de l'adresse](https://docs.gravatar.com/rest/hash/), qui sert d'identifiant chez Gravatar :
```bash
printf '%s' gaspardsap@gmail.com | shasum -a 256
```
`printf '%s'` écrit l'adresse sans retour à la ligne (sinon l'empreinte change), et `shasum -a 256` calcule l'empreinte. Il suffit ensuite de l'ajouter à la fin de `https://gravatar.com/` pour arriver sur le profil.
![[20D_SHA256.png|500]]

Le [profil Gravatar](https://gravatar.com/otterwise5de9a30a61) est celui de **==Gaspard Sapinaud==**, « Hébéniste » dans « Le NORD ». 
Il fabrique des jouets en bois depuis 1987, et il a fait l'essentiel de sa carrière « dans un très grand atelier de jouets, dont je ne citerai pas le nom » : ça colle avec le billet Mastodon, c'est bien le vrai profil du lutin.
![[20D_Gravatar.png|500]]

> [!tip] À retenir 1
> Quand une adresse e-mail qui n'est pas un Gmail mène à un compte Google, c'est peut-être une adresse secondaire. L'écran d'invitation de Google Tag Manager (ou de Google Analytics) affiche alors l'adresse principale du compte, sans rien envoyer tant qu'on ne clique pas sur « Inviter ».

> [!tip] À retenir 2
> Dès qu'on a une adresse e-mail, il faut penser à Gravatar. Pas besoin d'outil payant : le profil public se trouve à `https://gravatar.com/` suivi de l'empreinte SHA-256 de l'adresse en minuscules (l'ancienne empreinte MD5 fonctionne aussi). Si un profil existe, on est redirigé vers sa page, avec le nom, la photo et la présentation que la personne y a renseignés.

---
Je termine **14ᵉ**. C'était un très bon challenge, qui m'a permis d'apprendre l'existence de la méthode avec Google Tag Manager : il méritait bien son tag de difficulté Expert.
![[20D_Score.png|500]]
