---
title: Infostealer Logs
tags:
  - ChallOsint
  - Osint
  - wayback
  - CTI
  - OsintIndustries
  - ChristmasCTF26
order: 4
description: RETEX du challenge "Infostealer Logs" (OSINT, 30 pts) du Christmas CTF 2026 d'OSINT Industries
---
> [!challmaker] OSINT Industries
## Énoncé
>![[OICC_IL.webp|500]]
>
> **Rules**
> - Passive OSINT only
> - No interaction with people, places, or accounts
> - No authentication or recovery attempts
> - Reasoning and analysis only
>
> **Scenario**
> On October 18, 2026, an unverified database containing alleged Coinbase infostealer logs was uploaded on bf.st. You are tasked with identifying the username of the threat actor who published it.
>
> **Starting Material**
> - scenario
>
> **Challenge Objective**
> Your task is to identify:
> 1. The username of the threat actor.
>
>> *Flag format:* `OSINT{username}`
>> *Example (not the answer):* `OSINT{H4ck3r01T}`

## Retex
L'énoncé nous donne tout ce qu'il faut : un site, `bf.st` (BreachForums), et une date, le 18 octobre 2026. Les règles imposant de l'OSINT passif, on ne va pas sur le forum lui-même : on passe par la **Wayback Machine** pour voir à quoi il ressemblait ce jour-là.

![[OICC_IL_Wayback.webp]]

Coup de chance, il y a deux captures le 18 octobre. En ouvrant la page d'accueil archivée, on passe sur l'onglet **Leaks**, qui contient une section *Stealer Logs*. On y voit déjà un certain **==ElPatrickCC==**, et l'encart *Latest Activity* à droite nous montre un sujet **COINBASE STEALER LOGS** avec ce même pseudo.

![[OICC_IL_Forum.webp]]

>[!tip] À retenir
> Pas besoin d'aller sur un forum cybercriminel pour savoir ce qui s'y est publié : une archive web suffit souvent. Attention toutefois, *Latest Posts* affiche l'auteur du **dernier message** d'un sujet, qui n'est pas forcément celui qui l'a créé.

---
Je termine **3ᵉ** sur ce challenge, sur 34 résolutions au moment de ma capture.
![[OICC_IL_Score.webp|400]]
