---
title: 7 Décembre
tags:
  - ChallOsint
  - Osint
  - wayback
  - Osint4fun
  - AdventOfOsint
order: 8
description: RETEX du challenge du 7 décembre de l'Advent Of Osint 2026 d'OSINT4Fun
---
> [!challmaker] Oscar Zulu
## Énoncé
> Durant le mois de décembre 1996, le webzine anglais « Game Over! » publie la liste de son Top 25 des jeux vidéo dans le cadre d'un concours de Noël.
>
> Quels jeux étaient 8e et 25e ?
>> *Format de réponse :* [2 noms de jeux vidéo]

## Retex
Un webzine de 1996, c'est un site web qui a disparu depuis longtemps, et « Game Over » est un nom bien trop courant : Google et Bing ne donnent rien d'utile. Il faut chercher directement dans les archives du web, avec la ==Wayback Machine==.

Sa barre de recherche n'accepte pas seulement une URL : avec des mots-clés, elle cherche parmi les sites archivés. On tape « game over magazine » :
![[7D_Recherche.png|500]]
Plusieurs sites de jeux vidéo ressortent, mais on cherche un site anglais déjà en ligne en 1996. En descendant dans la liste, on trouve ==game-over.co.uk== : un domaine britannique, avec des captures « from 1996 ». C'est le seul « Game Over » de la liste archivé dès 1996 (game-over.com ne l'est qu'à partir de 2000).
![[7D_Resultat.png|500]]

L'accueil archivé le ==21 décembre 1996== annonce le numéro de décembre (« Issue 6: December 1996 ») et un concours de Noël : « Click below for the Competition!! », au-dessus d'un « Merry Christmas ». Le lien mène à la page `/comp/compo.htm`.
![[7D_Accueil.png|500]]

Cette page n'a été archivée qu'une seule fois, le ==17 janvier 1997==. C'est le « Game-Over! readers Top 25 PC games of 1996 », le classement des meilleurs jeux PC de 1996 élu par les lecteurs, avec Quake à la 1ʳᵉ place. Chaque jeu du classement était à gagner, d'où le nom du gagnant sous chaque titre.

En 8ᵉ position, on trouve ==Wing Commander IV== (Electronic Arts) :
![[7D_Top25_1.webp|500]]
Et en 25ᵉ position ==Rebel Assault 2== (Lucas Arts) :
![[7D_Top25_2.webp|500]]
La réponse est donc **==Wing Commander IV Rebel Assault 2==**.

---
Je termine **9ᵉ**. Le challenge était sympa, mais j'ai mis pas mal de temps à trouver l'URL du site qui nous intéressait.
![[7D_Score.png|500]]
