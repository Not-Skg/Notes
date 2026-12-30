---
title: The Shadows
tags:
  - ChallOsint
  - Osint
  - googlelens
  - suncalc
  - OsintIndustries
  - ChristmasCTF26
order: 6
description: RETEX du challenge "The Shadows" (OSINT, 30 pts) du Christmas CTF 2026 d'OSINT Industries
---
> [!challmaker] OSINT Industries
## Énoncé
>![[OICC_TS.webp|500]]
>
> **Rules**
> - Passive OSINT only
> - No interaction with people, places, or accounts
> - No authentication or recovery attempts
> - Reasoning and analysis only
>
> Do not publish any writeup before the end of the event (25/12/26).
>
> **Scenario**
> A picture was taken on 7 August 2023. Nothing else is known about it. All you have is shadows.
>
> **Starting Material**
> - `The_Shadows.png`
>
> ![[OICC_TS_Photo.webp|500]]
>
> **Challenge Objective**
> Your task is to identify:
> 1. Which city it was taken in.
> 2. What time (local) it was taken.
>
>> *Flag format:* `OSINT{city_time}`
>> *Example (not the answer):* `OSINT{Paris_13:00}`

## Retex
La photo n'a aucune métadonnée utile, mais elle montre un bâtiment très reconnaissable. Une recherche inversée suffit à l'identifier :

![[OICC_TS_Lens.webp]]

C'est le **Frac Sud** (Cité de l'art contemporain, Kengo Kuma), à **==Marseille==**. La moitié du flag est trouvée.

Reste l'heure, et c'est là que ça se complique. Sur la photo, la limite de l'ombre au sol forme une ligne presque **horizontale**, qui suit le trottoir (trait rose à gauche). Je pars donc du principe qu'elle est **parallèle au trottoir**, et je reporte cette même ligne sur la carte de **SunCalc**, le long du boulevard de Dunkerque (trait rose à droite) :

![[OICC_TS_SunCalc_2025.webp]]

Je me positionne ensuite sur le haut de l'immeuble situé derrière le photographe (Cap Joliette), je règle la date au 7 août 2023 et je cherche l'heure à laquelle son ombre arrive sur cette ligne.

J'arrive à des horaires comme **20h25**, mais aucun flag ne passe dans ces alentours.

C'est là que je comprends qu'on peut renseigner la **hauteur d'un objet** dans SunCalc. Une recherche Google m'apprend que l'immeuble mesure environ **28 m** :

![[OICC_TS_Hauteur_Recherche.webp]]
![[OICC_TS_Hauteur.webp]]

En reportant cette hauteur, je tombe sur **15h40**, qui ne passe pas non plus.

![[OICC_TS_SunCalc_1540.webp]]

Le problème, c'est qu'avec la photo il n'y a aucun moyen de savoir si la limite de l'ombre est réellement parallèle au trottoir ou légèrement désaxée. Ça laisse un jeu de **25 minutes**, entre 15h20 et 15h45 :

![[OICC_TS_SunCalc_Jeu.webp]]

Il ne me reste qu'à tester jusqu'à trouver celui que le challmaker attendait : **==15h25==**.

>[!tip] À retenir
> Renseigner la hauteur du bâtiment dans SunCalc change complètement le résultat. Et les ombres donnent une **fourchette** horaire, pas une heure à la minute près.

C'est le seul challenge qui m'a un peu frustré, et c'est pour cette raison : le flag attendu est très précis, alors qu'avec les ombres et la date, il n'est possible que d'approcher l'heure. Ça le rend un peu « guessy ».

---
Devoir tester plusieurs flags m'a un peu ennuyé, du coup j'ai arrêté le premier jour et je ne m'y suis remis que quelques jours plus tard, le 15 décembre (soit 6 jours après).
Je termine **15ᵉ** sur ce challenge, sur 22 résolutions au moment de ma capture.
![[OICC_TS_Score.webp|400]]
