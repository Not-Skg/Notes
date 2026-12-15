---
title: Hardware Pivot
tags:
  - ChallOsint
  - Osint
  - exif
  - stolencamerafinder
  - UKOsint
  - OperationHorizon
order: 6
description: RETEX du challenge Hardware Pivot de la série Operation Horizon (UK Osint)
---
## Énoncé
> Excellent work finding the remaining metadata. The target appears to have successfully removed the camera Make and Model tags. Are you able to identify what that make and model of the camera is?
>
> Task: Identify the make and model of the camera used to take the photo.
>> *Format de réponse :* osintuk{canon_eos_r5}, avec des underscores à la place des espaces

## Retex
On repart de l'image trouvée dans [[The Failed Scrub]]. Les champs de marque et de modèle ont bien été effacés, dans ce fichier comme dans les 499 autres. Mais img_1191.jpg contient encore le ==numéro de série== du boîtier : 6004615.
![[OH_HP_1.webp|500]]
Un numéro de série est propre à un appareil précis. Si ce même appareil a pris d'autres photos publiées en ligne avec leurs métadonnées intactes, elles donneront la marque et le modèle.

Une recherche Google sur ce numéro mélange surtout des résultats sans rapport, où le même nombre sert de référence produit ou de nom de fichier : il faut un moteur qui indexe les numéros de série des photos publiées. C'est le rôle de [Stolen Camera Finder](https://www.stolencamerafinder.com), conçu pour aider à retrouver un appareil volé. On y dépose la photo, le site lit lui-même le numéro de série dans l'EXIF, puis cherche les photos prises par le même boîtier.
![[OH_HP_2.png|500]]
Cinq photos du 11 janvier 2025 portent ce numéro, et toutes indiquent ==nikon corporation - nikon z 8==. Le site rappelle que deux marques différentes peuvent partager un même numéro de série : ici, les cinq résultats concordent.

La réponse est **==osintuk{nikon_z_8}==**.

---
***Les autres challenges de la série [[Operation Horizon]] :***
 · | · [[Operation Horizon (chall)|Operation Horizon]]
 · | · [[Low and Slow]]
 · | · [[The Scenic Route]]
 · | · [[The Failed Scrub]]
 · | · Hardware Pivot
