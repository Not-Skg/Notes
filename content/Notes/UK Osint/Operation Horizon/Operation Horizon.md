---
title: Operation Horizon
tags:
  - ChallOsint
  - Osint
  - exif
  - jq
  - awk
  - UKOsint
  - OperationHorizon
order: 1
description: RETEX de la série de challenges Operation Horizon proposée sur UK Osint
---
**Operation Horizon** est une suite de cinq challenges proposés sur UK Osint, qui partagent le même thème : chacun part d'un jeu de données trop gros pour être traité à la main ou dans un tableur, il faut quelques commandes pour trier, filtrer et compter, puis savoir lire le résultat.

J'ai trouvé cette série très qualitative et très pédagogique. Les jeux de données ont des tailles réalistes, la difficulté monte progressivement, et plusieurs challenges cachent un leurre qui oblige à vérifier son résultat au lieu de s'arrêter au premier candidat. Tout se fait avec les outils de base du terminal (`jq`, `grep`, `cut`, `sort`, `uniq`, `awk`, `exiftool`). Pour démarrer avec ces outils, le tuto de DEGUN [Chercher et analyser des données sans Excel](https://ozdegun.substack.com/p/tuto-chercher-et-analyser-des-donnees) est une très bonne base.

Je ne mets pas les fichiers originaux à disposition, car ils sont un peu lourds. J'invite plutôt les lecteurs à tenter les challenges par eux-mêmes sur le [site de UK Osint](https://ctf.osint.uk), avant de lire les retex.

***Les challenges de la série :***
 · | · [[Operation Horizon (chall)|Operation Horizon]] : un export de 20 000 publications d'un réseau social, où il faut repérer un compte qui répète la même phrase sous les publications de plusieurs auteurs.
 · | · [[Low and Slow]] : trois jours de journaux de pare-feu, 200 000 lignes, et une attaque par force brute de quelques secondes à isoler.
 · | · [[The Scenic Route]] : plus de 15 000 positions GPS noyées sous de fausses coordonnées, à filtrer avant de les placer sur une carte.
 · | · [[The Failed Scrub]] : 500 photos de carrés de couleur, dont les métadonnées auraient dû être effacées.
 · | · [[Hardware Pivot]] : la suite du précédent, pour retrouver l'appareil photo à partir de ce qui reste.
