---
title: 5 Décembre
tags:
  - ChallOsint
  - Osint
  - googlelens
  - gallica
  - Osint4fun
  - AdventOfOsint
order: 6
description: RETEX du challenge du 5 décembre de l'Advent Of Osint 2026 d'OSINT4Fun
---
> [!challmaker] OSINT4FUN
## Énoncé
> On retrouve cette photo dans un vieux numéro du magazine de la Marine Nationale.
> ![[5 December 2026.jpg|200]]
> Quelques pages plus loin, un article raconte le sauvetage d'un bateau en perdition par un Breguet Atlantic.
> Quel est le nom de ce bateau ?
>> *Format de réponse :* Fleur des Vagues

## Retex
Il faut d'abord identifier le phare : une tour blanche et effilée, avec une longue bande verticale de pavés de verre. Une recherche Google Lens sur la photo donne le ==phare de l'Armandèche==, à La Chaume, aux Sables-d'Olonne (Vendée), construit en 1968.
![[5D_Lens.webp|500]]

Reste à trouver le magazine. Une recherche Google « magazine de la Marine nationale » donne tout de suite ==Cols bleus==, avec une page « Les archives » sur son site.
![[5D_Google.png|500]]
Le site ne met en ligne que les numéros récents, mais sa [page des archives](https://www.colsbleus.defense.gouv.fr/fr/le-mag/archives) renvoie vers les « Archives complètes » sur ==Gallica== : tous les numéros depuis 1945, avec une recherche plein texte dans les pages scannées.

Dans la recherche avancée de Gallica, on se limite au titre Cols bleus et on combine les trois éléments de l'énoncé : « Breguet Atlantic », « bateau en perdition » et « phare de l'Armandèche ». Un seul numéro ressort : le ==n° 1817 du 22 septembre 1984==.
![[5D_Gallica.png|500]]
En page 12, dans un article sur l'histoire des phares français, on retrouve la photo de l'énoncé, avec sa légende : « Le phare de l'Armandèche (La Chaume en Vendée) construit en 1968 ».
![[5D_Phare.webp|500]]
Quelques pages plus loin, en page 21, l'article « Sauvetage par un Atlantic » raconte qu'un Breguet Atlantic de Nîmes-Garons, détaché à Dakar, a décollé le 11 septembre 1984 pour chercher un voilier en perdition du côté des îles du Cap-Vert. Il le trouve mât rompu, faisant eau de toutes parts, lui largue des secours, puis déroute vers lui le pétrolier russe *Linkuva*, qui recueille le naufragé.
![[5D_Article.webp|500]]
Le voilier s'appelle **==Spirit of Australia==**.

---
Je termine **15ᵉ**. C'était un challenge sympa.
![[5D_Score.png|500]]
