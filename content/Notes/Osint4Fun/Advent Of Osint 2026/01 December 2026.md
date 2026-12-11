---
title: 1 Décembre
tags:
  - ChallOsint
  - Osint
  - exif
  - Osint4fun
  - AdventOfOsint
order: 2
description: RETEX du challenge du 1 décembre de l'Advent Of Osint 2026 d'OSINT4Fun
---
> [!challmaker] OSINT4FUN
## Énoncé
> **JOURNAL #1**
>
> *7 novembre 2026, 6h45*
> Noël en métropole c'est chouette mais un peu sombre et froid.
> Allez je quitte l'hôtel et c'est parti pour quelques heures d'avion avant de profiter de la mer et du soleil !
> ![[1 December 2026.jpg|500]]
> Quel est le numéro du vol que je vais prendre ?
>> *Format de réponse :* XF1234

## Retex
Sur la photo, il y a trois indices : une valise, des billets de 1000 francs CFA émis par la ==BCEAO== (la banque centrale des États de l'Afrique de l'Ouest) et une boîte de ==Malarone==, un traitement préventif contre le paludisme.
![[1D_Indices.webp|500]]
On part donc vers un pays d'Afrique de l'Ouest de la zone franc CFA, et le texte précise qu'il y aura la mer.

Reste à savoir d'où on part. Le texte dit qu'on quitte l'hôtel, et une photo garde parfois la position GPS de l'appareil dans ses métadonnées. Un coup d'exiftool sur l'image :
```bash
exiftool "1 December.jpg"
```
![[1D_Exif.webp|500]]
Les dernières lignes donnent la position : `47° 9' 36.36" N, 1° 35' 46.87" W`.

On colle ces coordonnées dans Google Maps, et le point tombe pile sur le ==B&B HOTEL Nantes Aéroport==, à Bouguenais, juste à côté de l'==aéroport Nantes Atlantique==. C'est bien l'hôtel dont parle le texte.
![[1D_Maps.webp|500]]

Depuis Nantes, la seule destination directe dans la zone BCEAO avec la mer, c'est Dakar, au Sénégal. Et la [page de la ligne Nantes → Dakar](https://info.flightmapper.net/route/YY_NTE_DSS) sur FlightMapper montre que tous les vols sont opérés par Transavia France, toujours sous le même numéro.
![[1D_Vol.webp|500]]
Quel que soit le jour, le vol est le **==TO8020==**.

---
Je termine **59ᵉ** sur ce challenge : j'ai commencé un peu en retard.
![[1D_Score.png|500]]
