---
title: The Backtrack
tags:
  - ChallOsint
  - Osint
  - wayback
  - whois
  - CTI
  - OsintIndustries
  - ChristmasCTF26
order: 9
description: RETEX du challenge "The Backtrack" (OSINT, 150 pts) du Christmas CTF 2026 d'OSINT Industries
---
> [!challmaker] OSINT Industries
## Énoncé
>![[OICC_TB.webp|500]]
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
> In September 2022, an anonymous hacker calling themselves Bjorka caused a scandal across Indonesia. Bjorka leaked 1.3 billion SIM card records, 105 million voter records and secret letters addressed to the President. Bjorka also mocked and doxxed government officials on Twitter as @Bjorkanism, then moved to Telegram after the account was suspended.
> Police arrested several suspects. Each time, an account using the name came back with new leaks.
> Intelligence suggests Bjorka runs a website listing leaked databases for sale. Buyers are told to make contact through a Proton Mail address.
>
> **Starting Material**
> - Scenario
>
> **Challenge Objective**
> Your task is to rebuild the timeline of how Bjorka set up their infrastructure by identifying:
> 1. The website's domain.
> 2. When it was registered.
> 3. When his proton mail was created.
> 4. When his telegram channel was created.
>
>> *Flag format:* `OSINT{domain_DD/MM/YYYY_DD/MM/YYYY_DD/MM/YYYY}`
>> *Example (not the answer):* `OSINT{example.com_20/01/2017_21/01/2014_23/02/2017}`

## Retex
Pas d'image ni de fichier cette fois-ci, seulement un scénario. Et comme il faut rester en passif, pas question d'aller sur le site de Bjorka : je suis passé uniquement par des articles, des archives et des sources tierces.

Commençons par le domaine. Un [rapport de DarkOwl](https://www.darkowl.com/blog-content/darknet-threat-actor-report-bjorka/) d'octobre 2022 parle de `bjork[.]ai`.

![[OICC_TB_DarkOwl.webp]]

C'est une fausse piste : Bjorka a perdu ce domaine depuis, et l'adresse de contact n'était pas chez Proton.

Par contre, un [article de StealthMole](https://stealthmole-intelligence-hub.blogspot.com/2025/10/the-bjorka-illusion-how-one-hacker_24.html) mentionne un autre site, mais avec un nom masqué : `N******.**t`.

![[OICC_TB_StealthMole.webp]]

En cherchant simplement `Bjorka leak database website`, on trouve `netleaks[.]net`, avec "Bjorka" en titre. Ça commence et ça finit comme le nom masqué, donc ça colle.

![[OICC_TB_Recherche.webp]]

Pour savoir quand il a été enregistré, il suffit de regarder son WHOIS : le **01/10/2022**.

![[OICC_TB_Whois.webp]]

Pour l'adresse Proton, on peut utiliser la **Wayback Machine**. Sur la page de contact archivée, on trouve **bjorka@pm.me**. Au passage, la page a la même présentation que celle de l'article de StealthMole, ce qui confirme que c'est le bon site.

![[OICC_TB_Contact.webp]]

Il faut maintenant sa date de création. Ça tombe bien, Proton publie la clé PGP de chacune de ses adresses, avec la date à laquelle elle a été générée. Il suffit d'interroger [son serveur de clés](https://api.protonmail.ch/pks/lookup?op=index&search=bjorka@pm.me) :

![[OICC_TB_Proton.webp]]

`1605030817` est une date au format Unix, qui correspond au **10/11/2020**.

Il ne manque plus que le canal Telegram. Une version de 2024 de la page d'accueil, toujours sur la Wayback Machine, renvoie vers `bjorqachannel`. Et son [tout premier message](https://web.archive.org/web/20240525141909/https://t.me/bjorqachannel/1?embed=1&mode=tme) est archivé lui aussi : c'est le message automatique de création du canal, daté du **19/11/2022**.

![[OICC_TB_Telegram.webp]]

Le flag était donc : **==OSINT{netleaks.net_01/10/2022_10/11/2020_19/11/2022}==**, validé au premier essai !

>[!tip] À retenir
> La clé PGP publique d'une adresse Proton donne sa date de création (sauf si la clé a été régénérée depuis). Et la Wayback Machine permet de retrouver des pages et des canaux qui ne sont plus en ligne.

---
Je termine **8ᵉ** sur ce challenge, sur 30 résolutions au moment de ma capture.
![[OICC_TB_Score.webp|400]]
