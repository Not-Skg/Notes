---
title: 6 Décembre
tags:
  - ChallOsint
  - Osint
  - psa
  - Osint4fun
  - AdventOfOsint
order: 7
description: RETEX du challenge du 6 décembre de l'Advent Of Osint 2026 d'OSINT4Fun
---
> [!challmaker] Foxanthrope
## Énoncé [1/2]
> Tout bon collectionneur sait que chaque carte possède son histoire. Certaines sont communes, d'autres beaucoup plus rares. Certaines ont même traversé les années en passant entre les mains de personnes particulières.
>
> Un collectionneur a récemment retrouvé une ancienne photographie dans ses archives et aimerait en apprendre davantage sur l'histoire de cette pièce. Malheureusement, il ne dispose plus d'aucune information à son sujet.
>
> Il compte sur vous pour faire la lumière sur cette affaire. Saurez-vous découvrir l'histoire qui se cache derrière cette photographie ?
> ![[6 December 2026.jpg|200]]
> Quel est le nom du Pokémon figurant sur la face de cette carte ?
>> *Format de réponse :* Bulbizarre

## Retex [1/2]
La photo ne montre que le dos de la carte. Mais la carte est dans un boîtier ==PSA==, une société américaine qui authentifie et note les cartes de collection, et l'étiquette porte son numéro de certificat : ==75772920==.

PSA permet de vérifier n'importe quel certificat sur son site : on tape le numéro dans « Vérification de certificat », ou on va directement sur `https://www.psacard.com/cert/75772920`. [La fiche](https://www.psacard.com/cert/75772920) correspond à une carte « 2007 Pokemon POP Series 6 #9 Pikachu-Holo », avec les photos du recto et du verso.
![[6D_PSA.webp|500]]
Le Pokémon est donc **==Pikachu==**.

## Énoncé [2/2]
> Quel est le prénom et le nom de l'illustratrice qui a signé cette carte, et à l'occasion de quel événement spécifique cette dédicace a-t-elle eu lieu ?
>> *Format de réponse :* Isabel Haiku Orlando Special Event

## Retex [2/2]
Plus bas sur la même fiche, la ligne « Signataire principal » donne le nom de l'illustratrice : ==Kagemaru Himeno==. La mention PSA/DNA indique que son autographe a lui aussi été authentifié.
![[6D_Signataire.png|500]]
Reste l'événement. En zoomant sur la photo du recto, on voit qu'elle a dessiné un Pikachu à côté de sa signature et noté la date : ==3-26-2023==, soit le 26 mars 2023 (au format américain mois-jour-année).
![[6D_Date.webp|500]]
On a maintenant un nom et une date. Il suffit de les combiner dans une recherche Google : `Kagemaru Himeno signing March 2023`. Le premier résultat vient d'==Elite Fourum==, le forum de référence des collectionneurs de cartes Pokémon, qui ouvre un fil pour chaque séance de dédicaces.
![[6D_Google.webp|500]]
Dans ce fil, l'organisateur annonce en février 2023 que Kagemaru Himeno sera l'illustratrice invitée des ==2023 Charlotte Regional Championships==, du 24 au 26 mars 2023. La date écrite sur la carte tombe le dernier jour de ce tournoi Pokémon.
![[6D_Forum.webp|500]]
La réponse est donc **==Kagemaru Himeno Charlotte Regional Championships==**.

## Question bonus
> Fouillez le code source ou les données cachées de la page de certification.
>
> À quelle date exacte et à quelle heure précise la carte a-t-elle été scannée et prise en compte par les services de PSA ?

## Retex bonus
Cette question n'a pas de case de réponse : le challenge invite à en discuter sur le Discord d'OSINT-FR ou d'OSINT4FUN.

Comme le suggère l'énoncé, on ouvre le code source de la fiche (Cmd+Option+U sur Mac, Ctrl+U sur Windows). Il faut le faire depuis la fiche elle-même. Une recherche de `createdOn` mène au JSON `images`, qui décrit les deux scans de la carte. Il se trouve juste après le fil d'Ariane de la page, qui confirme qu'on est sur la bonne carte : « 2007 Pokemon Pop Series 6 », puis « Pikachu-Holo #9 ».
![[6D_Source.webp|500]]
Une fois remis en forme, l'extrait utile donne :
```json
"images": [
  { "imageId": "y7PtMLwM_UWs40TxfNG9PA", "createdOn": "2023-06-02T18:29:51.849000+00:00", ... },
  { "imageId": "G-YBi2jFmkOrQqdEGyBelQ", "createdOn": "2023-06-02T18:29:52.812000+00:00", ... }
]
```
Les deux scans ont été enregistrés le ==2 juin 2023==, à une seconde d'écart : le recto à 18:29:51.849 et le verso à ==18:29:52.812== (heure UTC).

On peut le recouper avec le serveur qui héberge les photos, ==CloudFront==, le service de diffusion d'Amazon. Le même JSON donne l'adresse du scan original (`originalPath`), et le serveur indique dans l'en-tête HTTP ==Last-Modified== quand le fichier a été déposé. `curl -I` n'affiche que les en-têtes de la réponse :
![[6D_Curl.png|500]]
Le fichier du verso est daté de 18:29:53, moins d'une seconde après son `createdOn`.

La carte a donc été scannée et prise en compte par PSA le **==2 juin 2023 à 18:29:53 UTC==**, soit 11:29:53 à l'heure de la Californie, où se trouve PSA. Foxanthrope a validé cette réponse sur Discord.

---
Je termine **9ᵉ**. J'ai été surpris par le thème du challenge, mais il était cool.
![[6D_Score.png|500]]
