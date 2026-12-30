---
title: Ether Talk
tags:
  - ChallOsint
  - Osint
  - crypto
  - madrox
  - OsintIndustries
  - ChristmasCTF26
order: 10
description: RETEX du challenge "Ether Talk" (OSINT, 100 pts) du Christmas CTF 2026 d'OSINT Industries
---
> [!challmaker] OSINT Industries
## Énoncé
>![[OICC_ET.webp|500]]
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
> March 1, 2025
> An unusual transaction has surfaced on the Ethereum blockchain, drawing the attention of blockchain investigators.
> A mysterious message was sent to an Ethereum wallet identified as "Ronin Bridge Exploiter", an address publicly associated with the notorious Lazarus Group. The message contained an unexpected proposition: an invitation to join forces in a coordinated exploit operation.
>
> **Starting Material**
> - Wallet : `0x098b716b8aaf21512996dc57eb0615e2383e2f96`
>
> **Challenge Objective**
> Your task is to identify :
> 1. The name of the wallet that sent the invitation.
>
> It is believed that the alliance also has a token on another blockchain.
> Identify :
>
> 2. The wallet address of the other blockchain's token creator.
>
>> *Flag format:* `OSINT{WalletName_CreatorAddress}`
>> *Example (not the answer):* `OSINT{The_Only_Wallet_7xKp9mQ2vR8nL4tY6wF3aB5cD1eH9jG2kM8pQ4sT6uV}`

## Retex
Le point de départ est le wallet du "Ronin Bridge Exploiter". J'en profite pour présenter mon nouvel outil, [Madrox](https://madrox.not-skg.fr/#0x098b716b8aaf21512996dc57eb0615e2383e2f96) : il affiche les transactions liées à un wallet en mettant en avant les messages qu'elles contiennent, déjà décodés.

En cherchant `Lazarus`, je tombe directement sur l'invitation, envoyée le 1er mars 2025 :

![[OICC_ET_Madrox.webp]]

L'expéditeur parle de lui et du "Orbit Bridge Hacker", et le message est signé "The Idols NFT Exploiter & Orbit Bridge Hacker". Le wallet qui l'envoie est donc **The Idols NFT Exploiter**, ce qui nous donne la première moitié du flag.

Le message annonce aussi un lancement sur Solana, et donne un lien vers [le canal Telegram](https://t.me/ExploitAlliance) de l'Exploit Alliance.

![[OICC_ET_Telegram.webp]]

En remontant le canal, on voit que "the Idols NFT exploiter" y est présenté comme l'un des fondateurs, ce qui confirme la première partie. Et dès le lendemain, ils publient l'adresse de leur token (CA) :

![[OICC_ET_Canal.webp]]

Il ne reste plus qu'à chercher [cette adresse sur Solscan](https://solscan.io/token/BHTSDgjSv8bvivjxPs4QAu8szs6h9fosD4HQ1VmwdrV3). C'est bien le token "Exploit Alliance (eA)", et le wallet de son créateur est affiché dans le champ **Creator**.

![[OICC_ET_Solscan.webp]]

Le flag était donc : **==OSINT{The_Idols_NFT_Exploiter_87RnYyxgsGfMTrGML9V1stJDcWi4n17UMFi6p3BTG8gr}==**

>[!tip] À retenir
> Une transaction Ethereum peut transporter un message dans son champ « input data ». Il suffit de le décoder, et il peut contenir des liens qui mènent hors de la blockchain.

---
Je termine **6ᵉ** sur ce challenge, sur 39 résolutions au moment de ma capture.
![[OICC_ET_Score.webp|400]]
