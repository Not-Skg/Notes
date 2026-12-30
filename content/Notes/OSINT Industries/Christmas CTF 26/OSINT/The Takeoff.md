---
title: The Takeoff
tags:
  - ChallOsint
  - Osint
  - googlelens
  - streetview
  - adsb
  - OsintIndustries
  - ChristmasCTF26
order: 7
description: RETEX du challenge "The Takeoff" (OSINT, 100 pts) du Christmas CTF 2026 d'OSINT Industries
---
> [!challmaker] OSINT Industries
## Énoncé
>![[OICC_TT.webp|500]]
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
> On 2 February 2026 at 10:54:00 UTC (11:54:00 CET), a private jet departed from an undisclosed airport.
> Something was off about the departure. The aircraft left the runway, but there was no trace of it on the radar. It only showed up a few minutes later, already climbing.
>
> **Starting Material**
> - `takeoff.mov`
>
> ![[OICC_TT_Video.mp4]]
>
> **Challenge Objective**
> Your task is to identify:
> 1. The aircraft's registration number.
> 2. At what altitude (in feet) was the aircraft when its first position report was received?
>
>> *Flag format:* `OSINT{reg_alt}`
>> *Example (not the answer):* `OSINT{1T-XYZ_8125ft}`

## Retex
Le challenge était sorti depuis **2 jours** quand je m'y suis mis, je l'avais tout simplement oublié.

La vidéo montre un jet privé qui décolle. Pour savoir d'où, une recherche Lens sur la tour de contrôle ressort surtout l'aéroport de **Chambéry**.

![[OICC_TT_Lens_Tour.webp]]

On peut le confirmer sur Street View, avec la même tour, la même aérogare et les mêmes falaises derrière :

![[OICC_TT_SV.webp]]

Pour l'avion, c'est un peu plus compliqué : Lens propose plusieurs modèles d'**Embraer** qui se ressemblent beaucoup (Legacy 450, Legacy 500, Praetor 500, Praetor 600), souvent aux couleurs de **Flexjet** :

![[OICC_TT_Lens_Avion.webp]]

Deux détails permettent de trancher :
- **Les hublots** : j'en compte 7 par côté. Les Legacy 450 et Praetor 500, plus courts, n'en ont que 6. Il reste le Legacy 500 et le Praetor 600.
- **Les winglets** : ils sont grands. Les Praetor en ont des plus larges et plus hauts que les Legacy.

![[OICC_TT_Hublots.webp]]

C'est donc un **Praetor 600**.

Par contre, impossible de lire son immatriculation sur la vidéo.

Mais comme l'énoncé donne la date et l'heure du décollage, on peut utiliser le **Replay** d'ADS-B Exchange, qui permet de rejouer le trafic aérien d'une date passée. Voici ce que ça donne au-dessus de Chambéry [le 2 février 2026 à 10:55 UTC](https://globe.adsbexchange.com/?replay=2026-02-02-10:55&lat=45.63&lon=5.88&zoom=11).

Il n'y a que deux avions : un Cessna 172 et un **E550**, le type qui regroupe les Legacy 500 et les Praetor 600. C'est donc le nôtre, et son immatriculation est **9H-PFX** (9H pour Malte, où Flexjet immatricule ses avions en Europe).

![[OICC_TT_Replay.webp]]

On peut vérifier cette immatriculation avec les photos qui lui sont associées. Une recherche **9H-PFX** sur [JetPhotos](https://www.jetphotos.com/registration/9H-PFX) montre des photos d'un **Embraer Praetor 600** de **Flexjet**, ce qui colle avec le modèle identifié plus haut.

![[OICC_TT_JetPhotos.webp]]

Il ne manque plus que l'altitude. En ouvrant l'historique de l'avion à cette date, on peut se placer au tout début de sa trace : le premier point a été reçu à 10:55:01 UTC, à **5350 ft**.

![[OICC_TT_ADSBx.webp]]

Attention, d'autres agrégateurs (airplanes.live, adsb.lol, adsb.fi) ne démarrent la trace qu'à 10:55:02, à 5425 ft, et ce flag-là est refusé.

Le flag était donc : **==OSINT{9H-PFX_5350ft}==**

>[!tip] À retenir
> Tous les agrégateurs ADS-B n'ont pas les mêmes récepteurs. Quand la question porte sur le **premier** message reçu, il faut comparer les sources, et ne pas oublier ADS-B Exchange.

---
Je termine **24ᵉ** sur ce challenge, sur 55 résolutions au moment de ma capture.
Le challenge était un peu difficile, étant donné que je n'avais pas utilisé le bon agrégateur au début, mais il était quand même sympa.
![[OICC_TT_Score.webp|400]]
