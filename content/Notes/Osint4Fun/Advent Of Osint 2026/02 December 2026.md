---
title: 2 Décembre
tags:
  - ChallOsint
  - Osint
  - googlelens
  - streetview
  - Osint4fun
  - AdventOfOsint
order: 3
description: RETEX du challenge du 2 décembre de l'Advent Of Osint 2026 d'OSINT4Fun
---
> [!challmaker] Tacosint
## Énoncé
> Cette photo a été prise devant une boutique dont la maison mère a augmenté en 2026 le salaire de ses employés gagnant moins de 35 000€ brut.
> ![[2 December 2026.webp|500]]
> De combien (en euros brut) est cette augmentation ?
>> *Format de réponse :* 125

## Retex
Cette fois, pas de texte, juste une capture Street View. Deux bâtiments se détachent : à droite une grande tour de bureaux, et à gauche une flèche d'église.

Une recherche Google Lens sur la tour la reconnaît tout de suite : c'est la ==Tour Bretagne==, à Nantes.
![[2D_Lens.webp|500]]
On en déduit que la flèche à gauche est celle de la ==basilique Saint-Nicolas==, toute proche, et on le confirme dans Google Maps ou Google Earth.

Au niveau du bus, on voit aussi un rond-point. En vue satellite (Maps ou Earth), on cherche donc les ronds-points proches d'où l'on garde la même orientation : la basilique à gauche, la tour à droite.
![[2D_Sat.webp|500]]
On teste les plus proches dans Street View, et autour de la ==place de l'Écluse==, on retrouve le même arbre dans son bac carré.
![[2D_SV.webp|500]]

L'énoncé parle d'une boutique devant laquelle la photo a été prise. Il suffit donc de se retourner : juste dans le dos du photographe, il y a une boutique ==Orange==.
![[2D_Orange.webp|500]]

La maison mère, c'est donc Orange SA. Les augmentations de salaire sont fixées chaque année par un accord d'entreprise, et ces accords sont publiés sur [Légifrance](https://www.legifrance.gouv.fr/). On y trouve l'[accord salarial 2026 d'Orange SA](https://www.legifrance.gouv.fr/acco/id/ACCOTEXT000053766350), signé le 13 mars 2026.
![[2D_Legifrance.png|500]]
La page ne montre que les informations générales : le texte complet est dans le fichier DOCX à télécharger. L'article 3.1.1 fixe une augmentation collective pour les salaires de base inférieurs ou égaux à 35 000 € brut par an :
![[2D_Accord.png|500]]
L'augmentation est donc de **==400==** € brut par an.

>[!tip] À retenir
> Les accords d'entreprise (salaires, NAO, télétravail…) sont publics sur Légifrance. C'est souvent plus fiable que la presse ou les tracts pour un chiffre précis.

---
Je termine **56ᵉ**. J'ai été un peu lent sur celui-là, et j'ai été étonné de voir autant de monde finir avant moi.
![[2D_Score.png|500]]
