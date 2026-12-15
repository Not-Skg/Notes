---
title: The Failed Scrub
tags:
  - ChallOsint
  - Osint
  - exif
  - UKOsint
  - OperationHorizon
order: 5
description: RETEX du challenge The Failed Scrub de la série Operation Horizon (UK Osint)
---
## Énoncé
> We seized a folder containing 500 photos from our target. To avoid capturing any identifying background details in their environment, the target took extreme macro shots of solid color swatches, which is why the images just look like blank, coloured squares.
>
> They attempted to use an automated tool to scrub the EXIF metadata from all of these images before transmission, but we suspect the tool may have failed somewhere. Clicking through 500 blank images manually looking for properties is a waste of your time. Write a script to analyse the dataset and locate the un-scrubbed image.
>
> Task: Find the image with intact metadata in challenge_images.zip and extract the 16-character Image Unique ID.
>> *Format de réponse :* osintuk{1B2C3D4E5F6G7H8I}

## Retex
Le dossier `subject_images` contient les images, nommées img_1000.jpg, img_1001.jpg, etc. `ls | head` affiche les premiers noms, et `ls | wc -l` compte les fichiers, puisque `ls` en écrit un par ligne :
```bash
cd subject_images
ls | head
ls | wc -l
```
![[OH_TFS_1.png|500]]
Il y a bien ==500 images==, toutes des carrés de couleur unie. `exiftool`, l'outil de référence pour lire les métadonnées, montre d'abord à quoi ressemble un fichier nettoyé. Les premières lignes (nom, taille, dates) sont fournies par le Mac. Dans l'image elle-même, il ne reste que le bloc technique JFIF : ni appareil, ni réglages, ni date de prise de vue.
```bash
exiftool img_1000.jpg
```
![[OH_TFS_2.png|500]]

Plutôt que d'ouvrir les 500 fichiers un par un, on part d'une idée simple : les métadonnées sont écrites dans le fichier, donc une image qui les a gardées pèse plus lourd que les autres. `wc -c` compte les octets de chaque fichier (`*.jpg` les désigne tous), et `sort -rn` met les plus gros en tête :
```bash
wc -c *.jpg | sort -rn | head
```
![[OH_TFS_3.png|500]]
La première ligne, `total`, est la somme que `wc` ajoute quand on lui donne plusieurs fichiers. Juste en dessous, ==img_1191.jpg== pèse 1 125 octets, contre 823 à 825 pour toutes les autres.

On lit ses métadonnées :
```bash
exiftool img_1191.jpg
```
![[OH_TFS_4.webp|500]]
Le champ `Software` trahit l'échec du nettoyage : ==ExifScrub Pro v2.1 (Error: Partial Wipe)==. Les réglages de prise de vue, la date, un numéro de série et l'identifiant demandé sont restés.

La réponse est **==osintuk{8A92B4019C847291}==**.

---
***Les autres challenges de la série [[Operation Horizon]] :***
 · | · [[Operation Horizon (chall)|Operation Horizon]]
 · | · [[Low and Slow]]
 · | · [[The Scenic Route]]
 · | · The Failed Scrub
 · | · [[Hardware Pivot]]
