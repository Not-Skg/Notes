---
title: Package Dropoff
tags:
  - ChallOsint
  - Osint
  - morse
  - audio
  - uatu
  - OsintIndustries
  - ChristmasCTF26
order: 13
description: RETEX du challenge "Package Dropoff" (OSINT, 200 pts) du Christmas CTF 2026 d'OSINT Industries
---
> [!challmaker] OSINT Industries
## Énoncé
>![[OICC_PD.webp|500]]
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
> An undercover agent working for the Russian foreign intelligence service has transmitted the location of a dead drop. You have been given the recording of that transmission.
>
> **Starting Material**
> - dropoff.wav
>
> **Challenge Objective**
> Your task is to find out :
> 1. Who dropped the package.
> 2. Where he dropped it.
>
>> *Flag submission format:* `OSINT{firstname_lastname_location}`
>> *Example (not the answer):* `OSINT{Martha_Wick_Green_Tower}`

## Retex
Le fichier `dropoff.wav` est une suite de bips : du morse.

Ça tombe bien, mon extension UATU est faite pour ce genre de cas : elle s'ouvre dans un panneau à côté du navigateur et analyse le contenu des pages que je visite. Elle avait donc déjà repéré le fichier audio sur la page du challenge, il ne me restait plus qu'à cliquer sur "Analyser le son".

![[OICC_PD_UATU.webp]]

Le morse ne donne que des chiffres : `444 0 9 444 555 555...`
Ce sont en fait les touches d'un vieux clavier de téléphone : `444` pour I, `9` pour W, et `0` pour l'espace. L'extension le reconnaît et sort directement le message : 
`I WILL LEAVE THE PACKAGE AT D Q C J THREE U S EIGHT N TWO G X`

En remplaçant les chiffres écrits en toutes lettres, la fin du message donne `DQCJ3US8N2GX`, qui ressemble fortement à un [geohash](https://fr.wikipedia.org/wiki/Geohash).

Toujours dans l'extension, je peux le localiser sur une carte : il pointe vers Vienna, en Virginie, juste à côté de Washington.

![[OICC_PD_Geohash.webp]]

En ouvrant les coordonnées dans Google Maps, on obtient le nom du lieu : Foxstone Park.

![[OICC_PD_Foxstone.webp]]

J'ai donc le lieu, il ne manque plus que la personne. L'énoncé parle d'un "dead drop", essayons de combiner les deux dans une recherche : `"Foxstone Park" dead drop`.

![[OICC_PD_Recherche.webp]]

Le premier résultat est [une page du FBI](https://www.fbi.gov/image-repository/history/hanssen-drop-site.jpeg/view) qui présente ce parc comme le lieu de dépôt "Ellis" d'un certain Robert Hanssen. Il y cachait, sous une passerelle, des documents classifiés destinés à ses contacts russes.

![[OICC_PD_FBI.webp]]

D'après [sa fiche sur le site du FBI](https://www.fbi.gov/history/cases-and-criminals/robert-hanssen), c'était un agent du FBI qui a vendu des informations au KGB, puis au SVR, le service de renseignement extérieur russe. Ce qui colle parfaitement avec l'énoncé. Il a d'ailleurs été arrêté dans ce même parc le 18 février 2001, juste après y avoir déposé un dernier paquet.

Le flag était donc : **==OSINT{Robert_Hanssen_Foxstone_Park}==**

---
Je me suis lancé dessus un peu tard, mais je termine **15ᵉ** sur ce challenge, sur 28 résolutions au moment de ma capture.
![[OICC_PD_Score.webp|400]]
