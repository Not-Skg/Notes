---
title: The Number
tags:
  - ChallOsint
  - Osint
  - OsintIndustries
  - ChristmasCTF26
order: 8
description: RETEX du challenge "The Number" (EUROPOL, 100 pts) du Christmas CTF 2026 d'OSINT Industries
---
> [!challmaker] OSINT Industries
## Énoncé
>![[OICC_TN.webp|500]]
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
> As an OSINT analyst, you have been given the phone number of a fugitive wanted for a serious crime.
> Investigators believe a nickname is linked to this number, but they don't know what it is.
>
> **Starting Material**
> - Phone Number: `+3809***04807`
>
> **Challenge Objective**
> Your task is to identify:
> 1. The nickname linked to the given number.
>
>> *Flag format:* `OSINT{nickname}`
>> *Example (not the answer):* `OSINT{Ghost}`

## Retex
Comme pour le précédent, je l'ai commencé plus tard, parce que j'avais oublié de vérifier sa sortie. Pour une fois, j'avais envie de tester l'outil **OSINT Industries**, et ça a fonctionné plutôt rapidement.

Je lance une recherche sur le numéro. Sur les 69 sources interrogées, 7 répondent :

![[OICC_TN_Recherche.webp]]

Parmi les résultats, le compte Okru et SimplerMe donnent une identité, alors que le challenge demande un **pseudo**. La fiche qui m'intéresse est celle de **Calling App** (CallApp), qui remonte le nom sous lequel ce numéro est enregistré :

![[OICC_TN_Resultats.webp]]

On y trouve un identifiant, suivi d'un surnom : **Ростик** (Rostik), le diminutif de Ростислав (Rostislav).

![[OICC_TN_CallApp.webp]]

J'ai mon flag : **==OSINT{Ростик}==**

Les données personnelles qui ne servent pas à la résolution sont volontairement floutées.

>[!tip] À retenir
> Des applis comme CallApp montrent le nom que d'autres personnes ont donné à un numéro dans leurs contacts. C'est souvent là qu'on trouve les surnoms. Il faut aussi garder l'alphabet d'origine, ici le cyrillique.

---
Je termine **26ᵉ** sur ce challenge, sur 28 résolutions au moment de ma capture.
![[OICC_TN_Score.webp|400]]
