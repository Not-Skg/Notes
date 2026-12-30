---
title: The Mountains
tags:
  - ChallOsint
  - Osint
  - googlelens
  - streetview
  - OsintIndustries
  - ChristmasCTF26
order: 5
description: RETEX du challenge "The Mountains" (OSINT, 50 pts) du Christmas CTF 2026 d'OSINT Industries
---
> [!challmaker] OSINT Industries
## Énoncé
>![[OICC_TM.webp|500]]
>
> **Rules**
> - Passive OSINT only
> - No interaction with people, places, or accounts
> - No authentication or recovery attempts
> - Reasoning and analysis only
>
> **Scenario**
> You have been given a picture taken on a sunny winter morning from the balcony of a tourist residence somewhere in the mountains.
>
> **Starting Material**
> - `The_Mountains.jpeg`
>
> ![[OICC_TM_Photo.webp|500]]
>
> **Challenge Objective**
> Your task is to:
> 1. Find the name of the residence the picture was taken from.
>
>> *Flag format:* `OSINT{residence_name}`
>> *Remove words such as "Residence", "Club", etc. and just keep the name of the residence, written the way it is on Google Maps.*
>> *Example (not the answer):* `OSINT{The_King_of_Alps}`

## Retex
La photo regorge de détails : une enseigne **Artisan Boulanger**, deux panneaux sur l'îlot central d'un virage en épingle... Malheureusement la résolution ne me permet pas de tout lire.

![[OICC_TM_Enseigne.webp]]
![[OICC_TM_Panneaux.webp]]

J'arrive tout de même à déchiffrer **Preyerand**. L'IA de Google arrive visiblement à lire bien plus que moi, donc autant tenter une recherche inversée sur les panneaux :

![[OICC_TM_Lens.webp]]

On nous parle du quartier de Preyerand aux **Ménuires**. En cherchant Preyerand sur Google Maps, on tombe sur la rue de Preyerand, aux Ménuires : ça colle.

Reste à le confirmer avec **Street View**. Les images datent d'octobre 2024, sans neige, mais on retrouve tout de suite le virage, son îlot boisé, le cédez-le-passage, le grand panneau *Preyerand* et un panneau Sherpa au même endroit (le modèle a changé entre-temps). Sur la gauche, le chalet aux balcons en bois est là aussi.

![[OICC_TM_SV_Rond_Point.webp]]

Un peu plus loin, on retrouve l'enseigne **Artisan Boulanger**, avec le panneau orange à sa gauche :

![[OICC_TM_SV_Boulanger.webp]]

Enfin, sur la droite de la photo, le bâtiment à la verrière verte et ses deux panneaux rouges correspondent aussi :

![[OICC_TM_Droite.webp]]

Il ne reste plus qu'à identifier la résidence qui fait face à ce virage, d'où la photo a été prise : la **Résidence Club MMV Le Cœur des Loges**.

![[OICC_TM_Satellite.webp]]

On a notre flag : **==OSINT{Le_Cœur_des_Loges}==**

>[!tip] À retenir
> Même un texte illisible à l'œil peut être exploité par une recherche inversée. Il faut ensuite vérifier la réponse de l'IA sur le terrain, ici avec Street View, en comparant plusieurs éléments fixes.

---
Je décroche le **first blood** sur ce challenge, sur 60 résolutions au moment de ma capture.
![[OICC_TM_Score.webp|400]]
